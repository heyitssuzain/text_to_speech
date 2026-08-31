

# 🎙️ Text to Speech

A powerful cross-platform **Python Text-to-Speech application** built using **Microsoft Edge TTS**.

It converts Hindi, Hinglish, and English text into high-quality MP3 audio and supports extremely large text inputs.

## ✨ Features

- 🎙️ High-quality Microsoft Edge Neural voices
- 🇮🇳 Hindi Male and Female voices
- 🇮🇳 Indian English voices
- 📝 Supports Hindi, Hinglish, and English text
- 📚 Supports very large text, including 10,000, 20,000+ words
- 🧩 Automatically splits large text into safe chunks
- 🔗 Automatically merges all chunks into one MP3 file
- 🆔 Generates a unique filename every time
- 🗑️ Automatically removes temporary files
- 📱 Works on Android with Termux
- 🐧 Works on Linux
- 🪟 Works on Windows
- 🍎 Works on macOS

---

## 📦 Installation

### 📱 Android (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python ffmpeg git -y
```

Clone the repository:

```bash
git clone https://github.com/heyitssuzain/text_to_speech.git
```

Open the project folder:

```bash
cd text_to_speech
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python hinglish_tts.py
```

---

### 🐧 Ubuntu / Debian

```bash
sudo apt update
sudo apt install python3 python3-pip ffmpeg git -y
```

Clone the repository:

```bash
git clone https://github.com/heyitssuzain/text_to_speech.git
cd text_to_speech
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python3 hinglish_tts.py
```

---

### 🐧 Fedora

```bash
sudo dnf install python3 ffmpeg git
```

Then:

```bash
git clone https://github.com/heyitssuzain/text_to_speech.git
cd text_to_speech
pip install -r requirements.txt
python3 hinglish_tts.py
```

---

### 🐧 Arch Linux

```bash
sudo pacman -S python ffmpeg git
```

Then:

```bash
git clone https://github.com/heyitssuzain/text_to_speech.git
cd text_to_speech
pip install -r requirements.txt
python hinglish_tts.py
```

---

### 🍎 macOS

Install Python, Git, and FFmpeg:

```bash
brew install python ffmpeg git
```

Then:

```bash
git clone https://github.com/heyitssuzain/text_to_speech.git
cd text_to_speech
pip install -r requirements.txt
python3 hinglish_tts.py
```

---

### 🪟 Windows

Clone the repository:

```powershell
git clone https://github.com/heyitssuzain/text_to_speech.git
cd text_to_speech
```

Install Python dependencies:

```powershell
pip install -r requirements.txt
```

Install FFmpeg and make sure it is available in your system PATH.

Run:

```powershell
python hinglish_tts.py
```

---

## 🎤 Available Voices

| Option | Voice | Language |
|---|---|---|
| `1` | Hindi Male | `hi-IN-MadhurNeural` |
| `2` | Hindi Female | `hi-IN-SwaraNeural` |
| `3` | Indian English Male | `en-IN-PrabhatNeural` |
| `4` | Indian English Female | `en-IN-NeerjaNeural` |

---

## 🚀 How to Use

Run:

```bash
python hinglish_tts.py
```

Select your preferred voice.

Then paste your text into the terminal.

When you have finished entering the text, type:

```text
DONE
```

Example:

```text
Hello dosto, aaj hum ek interesting topic ke baare mein baat karenge.

DONE
```

The program will automatically:

1. Count your words
2. Split large text into safe chunks
3. Generate audio for every chunk
4. Merge all chunks into one MP3 file
5. Remove temporary files
6. Save the final audio

---

## 📁 Output

All generated audio files are saved inside:

```text
tts_output/
```

Every audio file gets a unique name:

```text
Hinglish_TTS_20260831_123456_a1b2c3d4.mp3
```

---

## 📱 Android Storage Permission

For Termux storage access, run:

```bash
termux-setup-storage
```

Then allow the storage permission.

---

## 📂 Project Structure

```text
text_to_speech/
│
├── hinglish_tts.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── tts_output/
```

---

## 🛠️ Technologies Used

- Python
- Microsoft Edge TTS
- FFmpeg
- AsyncIO

---

## ⚠️ Important

An active internet connection is required because Microsoft Edge TTS generates speech using an online service.

FFmpeg is required to merge large text audio chunks into one final MP3 file.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork this repository
2. Create a new branch
3. Make your changes
4. Submit a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

### 🔗 Repository

https://github.com/heyitssuzain/text_to_speech

---

Made with ❤️ by [heyitssuzain](https://github.com/heyitssuzain)
