# 🧠 Voice Emotion Recognition System

An AI-powered Voice Emotion Recognition application that detects human emotions from speech recordings using Deep Learning and the RAVDESS dataset.

## 🚀 Features

* 🎤 Upload voice recordings (.wav)
* 😊 Detect emotions from speech
* 📊 Display prediction confidence score
* 🎭 Supports multiple emotions
* 🌐 Interactive Gradio web interface
* ⚡ Fast and accurate predictions

## 🎯 Supported Emotions

* 😠 Angry
* 😌 Calm
* 🤢 Disgust
* 😨 Fear
* 😊 Happy
* 😐 Neutral
* 😢 Sad
* 😲 Surprise

## 📂 Dataset

This project uses the **RAVDESS (Ryerson Audio-Visual Database of Emotional Speech and Song)** dataset for training and evaluation.

## 🛠️ Technologies Used

* Python
* TensorFlow / Keras
* NumPy
* Librosa
* Gradio
* Scikit-learn
* Joblib

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/emotion-recognition.git
cd emotion-recognition
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
python app.py
```

The application will start locally and provide a browser link.

## 📸 Project Workflow

1. Upload a voice recording.
2. Audio features are extracted using MFCC.
3. The trained Deep Learning model analyzes the audio.
4. The system predicts the emotion.
5. Results are displayed with confidence score and emoji.

## 📁 Project Structure

```text
Emotion-Recognition/
│
├── app.py
├── emotion_model.pkl
├── requirements.txt
├── README.md
```

## 💡 Future Enhancements

* Real-time microphone emotion detection
* Emotion analytics dashboard
* Speech-to-text integration
* Emotion history tracking
* Multi-language support

## 👨‍💻 Author

**Singamsetty Koushik**

## 📜 License

This project is developed for educational and research purposes.
