from main import *
import time
def speak(value):
    engine.say(value)
    engine.runAndWait()

username = get_memory("name")
## CHECKING IF CALLED WITH NAME
wake_word = "Harshal"
# text = text.lower()
if wake_word not in text:
    # User did not call the assistant
    print("Wake word not detected")
    exit()
# Remove wake word from sentence
text = text.replace(wake_word, "").strip()


if "text" in locals():
    if "remember" in text:
        if "name" in text:
            save_memory("name", text.split()[-1])
        elif "city" in text:
            save_memory("city", text.split()[-1])
        elif "email" in text:
            save_memory("email", text.split()[-1])
        elif "phone number" in text:
            save_memory("phone", text.split()[-1])
        elif "address" in text:
            save_memory("address", text.split()[-1])
        elif "age" in text:
            save_memory("age", text.split()[-1])

    elif "what is my" in text:
        if "name" in text:
            name = get_memory("name")
            speak(name)
        elif "city" in text:
            city = get_memory("city")
            speak(city)
        elif "email" in text:
            email = get_memory("email")
            speak(email)
        elif "phone number" in text:
            phone = get_memory("phone")
            speak(phone)
        elif "address" in text:
            address = get_memory("address")
            speak(address)

    elif "where do i live" in text:
        city = get_memory("city")
        speak(city)
    elif "how old i am" in text:
        age = get_memory("age")
        speak(age)

## task to open / close /
    elif "open" in text:
        print("Opening...")

    elif "close" in text:
        pass

    elif "exit" in text:
        pass

    elif "start" in text:
        pass

    elif "shutdown" in text:
        pass

    else:
        if "text" in locals():
            response = model.generate_content(
                f"User name is {username}. Answer in about 50 words only. Be clear and helpful. {text}"
            )
            engine.say(response.text)
            time.sleep(5)
            engine.runAndWait()