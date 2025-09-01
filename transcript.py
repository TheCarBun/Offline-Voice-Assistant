from datetime import datetime


def write_ts(text: str):
    with open("transcript.md", 'a', encoding='utf-8') as f:
        f.write(text)


def clear_ts():
    with open("transcript.md", 'w') as f:
        f.write("")


def save_ts():
    try:
        with open("transcript.md", 'r', encoding='utf-8') as f:
            ts_text = f.read()

        filename = datetime.now().strftime('%H-%M-%S %d-%m-%Y')
        with open(f"transcripts/ts_{filename}.md", 'w', encoding='utf-8') as f:
            f.write(ts_text)
        print("Transcript Saved")
    except Exception as e:
        print(f"Error saving transcript: {e}")
