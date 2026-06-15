import gradio as gr
import joblib
import numpy as np

# Load model
model = joblib.load("emotion_model.pkl")

def predict_emotion(features):
    try:
        values = [float(x.strip()) for x in features.split(",")]

        data = np.array(values).reshape(1, -1)

        prediction = model.predict(data)[0]

        return f"🎭 Predicted Emotion: {prediction}"

    except Exception as e:
        return f"Error: {e}"

with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown(
        """
        # 🧠 Emotion Recognition System
        ### Detect Human Emotions using AI
        """
    )

    input_box = gr.Textbox(
        label="Enter Features",
        placeholder="0.12,0.45,0.78,0.91..."
    )

    output_box = gr.Textbox(
        label="Prediction"
    )

    predict_btn = gr.Button("🚀 Predict")

    predict_btn.click(
        predict_emotion,
        inputs=input_box,
        outputs=output_box
    )

demo.launch()