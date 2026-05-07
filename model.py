def rewrite_comment(text, tone):
    text = text.strip()

    if tone == "polite":
        return f"I understand your concern, but I would appreciate it if you could express it more respectfully. ({text})"

    elif tone == "professional":
        return f"Thank you for your feedback. However, the comment could be communicated in a more constructive manner."

    elif tone == "witty":
        return f"Wow, that was intense 😅. Maybe try saying it with a bit more kindness next time?"

    elif tone == "roast":
        return f"Did you type that with your keyboard or just your ego? 😂"

    else:
        return text