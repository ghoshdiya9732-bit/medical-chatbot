# import gradio as gr
# import os
# from groq import Groq
# import speech_recognition as sr
# import pyttsx3
# from PIL import Image

# # Groq client
# client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# engine = pyttsx3.init()

# def brain_doctor(image, audio):
#     # --------- VOICE TO TEXT ----------
#     recognizer = sr.Recognizer()
#     try:
#         with sr.AudioFile(audio) as source:
#             audio_data = recognizer.record(source)
#             user_text = recognizer.recognize_google(audio_data)
#     except:
#         user_text = "User asked about the uploaded image"

#     # --------- AI PROMPT ----------
#     prompt = f"""
#     The user uploaded a medical image.
#     The user said: "{user_text}"

#     Act like a doctor:
#     1. What could be the problem?
#     2. Is it dangerous?
#     3. Precautions
#     4. Home remedies
#     5. When to consult a doctor

#     Use simple language.
#     """

#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[{"role": "user", "content": prompt}]
#     )

#     answer = response.choices[0].message.content

#     # --------- TEXT TO SPEECH ----------
#     engine.say(answer)
#     engine.runAndWait()

#     return answer

# # --------- GRADIO UI ----------
# app = gr.Interface(
#     fn=brain_doctor,
#     inputs=[
#         gr.Image(type="filepath", label="Upload Image"),
#         gr.Audio(type="filepath", label="Speak your problem")
#     ],
#     outputs=gr.Textbox(label="Doctor's Response"),
#     title="🩺 AI Brain Doctor (Image + Voice)",
#     description="Upload an image, speak your issue, and get AI medical advice"
# )

# app.launch()


import gradio as gr
import os
from groq import Groq
import speech_recognition as sr
import pyttsx3

# ------------------ Groq Client ------------------
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# ------------------ Text to Speech Engine ------------------
engine = pyttsx3.init()

# ------------------ Main Function ------------------
def brain_doctor(image, audio):
    
    # --------- VOICE TO TEXT ----------
    recognizer = sr.Recognizer()
    
    if audio is not None:
        try:
            with sr.AudioFile(audio) as source:
                audio_data = recognizer.record(source)
                user_text = recognizer.recognize_google(audio_data)
        except:
            user_text = "User asked about the uploaded image."
    else:
        user_text = "User uploaded an image and wants medical advice."
    
    # --------- AI PROMPT ----------
    prompt = f"""
    The user uploaded a medical image.
    The user said: "{user_text}"

    Act like a professional doctor and explain:
    1. What could be the possible problem?
    2. Is it dangerous?
    3. Precautions to take
    4. Home remedies
    5. When to consult a real doctor

    Keep the explanation simple and clear.
    """

    # --------- Send to Groq ----------
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response.choices[0].message.content

    # --------- TEXT TO SPEECH ----------
    engine.say(answer)
    engine.runAndWait()

    return answer


# ------------------ Gradio UI ------------------
app = gr.Interface(
    fn=brain_doctor,
    inputs=[
        gr.Image(
            type="filepath",
            sources=["upload", "webcam"],   # Upload + Camera enabled
            label="Upload or Capture Image"
        ),
        gr.Audio(
            type="filepath",
            label="Speak your problem"
        )
    ],
    outputs=gr.Textbox(label="Doctor's Response"),
    title="🩺 AI Brain Doctor (Image + Voice)",
    description="Upload or capture an image, speak your issue, and get AI medical advice."
)

# ------------------ Launch App ------------------
app.launch()
