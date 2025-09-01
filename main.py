import ollama
from voice import speak, listen_once
from transcript import write_ts, clear_ts
from web_search import search_or_not, ai_search
from prompts import persona_prompt

MODEL_NAME = 'mistral'
WAKE_WORD = 'butler'

client = ollama.Client()

convo = []
convo_count = 5  # No. of chat message history to remember

clear_ts()
write_ts("# Transcript for AI Chat\n\n")


def invoke_ai(prompt: str):

    global convo
    convo = convo[-convo_count:]

    write_ts(f"**> User:** {prompt}\n\n")

    # ----------
    if search_or_not(prompt):
        web_context = ai_search(message=prompt)
        if web_context:
            convo.append({
                "role": "system",
                "content": f"Web search results for user query:\n{web_context}"
            })
    # ----------

    convo.append({"role": "user", "content": prompt})

    messages = [persona_prompt] + convo
    response = client.chat(model=MODEL_NAME, messages=messages)
    response_text = response.message.content
    print(">> AI: ", response_text)
    convo.append({"role": "ai", "content": response_text})
    write_ts(f"**>> AI:** {response_text}\n\n---\n\n")

    return response_text


def main():
    # Loop to always listen
    print("🎧 Assistant is listening for the wake word...")

    while True:
        try:
            text = listen_once()

            if text == "terminate":
                speak("Terminating sequence.")
                break
            if text is None:
                continue
            print(f"You said: {text}")

            if WAKE_WORD in text:
                speak("Yes, how can I help you?")
                command = listen_once(timeout=5)

                if command:
                    print(f"✅ Command received: {command}")

                    answer = invoke_ai(command)
                    speak(answer)
                else:
                    speak(
                        "I didn't catch that. Can you please try again by invoking wake word?")

        except KeyboardInterrupt:
            print("\n🛑 Exiting assistant.")
            break


if __name__ == "__main__":
    main()
