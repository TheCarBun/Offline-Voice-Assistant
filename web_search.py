import ollama
from ddgs import DDGS
import prompts
import trafilatura
import logging

logging.basicConfig(filename='logs.log', filemode='a', level=logging.INFO,
                    format='%(asctime)s %(levelname)s: %(message)s', datefmt='%H:%M:%S')


def get_response(prompt: dict):
    logging.info('> Getting Response..\n')
    response: ollama.ChatResponse = ollama.chat(
        model='qwen2.5:7b',
        messages=prompt
    )
    logging.info(f"Generated response:\n{response}\n\n")
    return response


def search_or_not(message: str):
    logging.info('> Deciding Search or Not..\n')
    prompt = prompts.search_or_not_prompt
    response = get_response([prompt, {"role": "user", "content": message}])

    content = response['message']['content']
    print(f'>> SEARCH OR NOT RESULT: {content}')

    if 'true' in content.lower():
        logging.info('> Web Search required\n\n')
        return True
    else:
        logging.info('> Web Search NOT required\n\n')
        return False


def generate_query(message: str):
    logging.info('> Generating Search Query..\n')
    prompt = prompts.search_query_prompt

    response = get_response([prompt, {"role": "user", "content": message}])

    logging.info(f'> Search Query Generated:\n{response.message.content}\n\n')
    return response.message.content


def duck_search(query: str):
    logging.info('> Searching DuckDuckGo...\n')
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        results_list = []
        results_txt = "Web Search Results:\n"
        for i, r in enumerate(results):
            results_list.append({
                'id': i,
                'link': r.get('href', 'No link found'),
                'search_description': r.get('body', 'No description found')
            })
            results_txt += f"{i+1}. {r.get('title', 'No Title Found')}\n{r.get('body', 'No Body Found')}\nURL: {r.get('href', 'No URL Found')}\n\n"
        logging.info(f'{results_txt}\n\n')
        return results_list


def best_search_results(message, s_results, query):
    logging.info('> Getting Best Search Results..\n')
    prompt = prompts.best_search_prompt
    best_msg = f'SEARCH_RESULTS: { s_results} \nUSER_PROMPT: {message} \nSEARCH_QUERY: {query}'

    for _ in range(2):
        try:
            response = get_response(
                [prompt, {"role": "user", "content": best_msg}]
            )
            logging.info(
                f'> Best Search Result Found: \n{s_results[int(response)]}\n\n')
            return int(response.message.content)
        except:
            continue
    logging.info(f'> Best Search Result Found(default): \n{s_results[0]}\n\n')
    return 0


def scrape_webpage(url):
    logging.info(f'> Scraping Webpage..\nURL: {url}\n')
    try:
        downloaded = trafilatura.fetch_url(url=url)
        extracted_text = trafilatura.extract(
            downloaded, include_formatting=True, include_links=True)
        logging.info(f'> Extracted Webpage Text: \n{extracted_text}\n\n')
        return extracted_text
    except Exception as e:
        logging.info(f'> Error Occured: {e}\n\n')
        return None


def contains_data_needed(message, search_content, query):
    logging.info(f'> Checking if content is present...\n')
    prompt = prompts.contains_data_prompt
    needed_prompt = f'PAGE_TEXT: {search_content} \nUSER_PROMPT: {message} \nSEARCH_QUERY: {query}'

    response = get_response(
        [prompt, {"role": "user", "content": needed_prompt}]
    )
    content = response.message.content

    if 'true' in content.lower():
        logging.info(f'> Content is present\n\n')
        return True
    else:
        logging.info(f'> Content is NOT present\n\n')
        return False


def ai_search(message: str):
    logging.info(f'>> AI Search Initiated...\n')
    context = None
    print('GENERATING SEARCH QUERY.')
    search_query = generate_query(message)
    if search_query[0] == '"':
        search_query = search_query[1:-1]

    search_results = duck_search(search_query)
    content_found = False

    while not content_found and len(search_results) > 0:
        best_result = best_search_results(
            message=message, s_results=search_results, query=search_query)
        try:
            page_link = search_results[best_result]['link']
        except:
            print('FAILED TO SELECT BEST SEARCH RESULT. TRYING AGAIN...')
            continue

        page_text = scrape_webpage(page_link)
        search_results.pop(best_result)

        if page_text and contains_data_needed(message=message, search_content=page_text, query=search_query):
            context = page_text
            content_found = True

    return context
