import asyncio
import edge_tts
import os
import re
import uuid
import subprocess
import shutil
from datetime import datetime


# ==============================
# CONFIGURATION
# ==============================

VOICES = {
    "1": {
        "name": "Hindi Male",
        "voice": "hi-IN-MadhurNeural",
    },
    "2": {
        "name": "Hindi Female",
        "voice": "hi-IN-SwaraNeural",
    },
    "3": {
        "name": "English India Male",
        "voice": "en-IN-PrabhatNeural",
    },
    "4": {
        "name": "English India Female",
        "voice": "en-IN-NeerjaNeural",
    },
}

# Edge TTS request safe chunk size
MAX_CHUNK_LENGTH = 4500


# ==============================
# TEXT CHUNKING
# ==============================

def split_text(text, max_length=MAX_CHUNK_LENGTH):
    """
    Large text ko intelligently chhote chunks me divide karta hai.
    Sentence ko unnecessarily break karne se bachne ki koshish karta hai.
    """

    # Extra spaces clean
    text = re.sub(r"\s+", " ", text).strip()

    if len(text) <= max_length:
        return [text]

    sentences = re.split(
        r'(?<=[.!?।])\s+',
        text
    )

    chunks = []
    current_chunk = ""

    for sentence in sentences:

        # Agar ek sentence khud bahut lamba hai
        if len(sentence) > max_length:

            if current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = ""

            words = sentence.split()
            temp = ""

            for word in words:
                if len(temp) + len(word) + 1 > max_length:
                    chunks.append(temp.strip())
                    temp = word
                else:
                    temp += " " + word if temp else word

            if temp:
                current_chunk = temp

            continue

        # Normal sentence chunking
        if len(current_chunk) + len(sentence) + 1 > max_length:

            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = sentence

        else:
            current_chunk += " " + sentence if current_chunk else sentence

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


# ==============================
# AUDIO MERGING
# ==============================

def merge_audio(audio_files, output_file):
    """
    ffmpeg se sabhi MP3 chunks ko ek single final MP3 me merge karta hai.
    """

    concat_file = "concat_list.txt"

    with open(concat_file, "w", encoding="utf-8") as f:
        for audio in audio_files:
            absolute_path = os.path.abspath(audio)
            f.write(f"file '{absolute_path}'\n")

    command = [
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        concat_file,
        "-c:a",
        "libmp3lame",
        "-b:a",
        "128k",
        output_file,
    ]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True
    )

    # Cleanup
    if os.path.exists(concat_file):
        os.remove(concat_file)

    if result.returncode != 0:
        print("\n❌ Audio merge failed!")
        print(result.stderr)
        return False

    return True


# ==============================
# TTS
# ==============================

async def text_to_speech(text, voice):

    # Unique folder
    unique_id = uuid.uuid4().hex[:8]

    temp_dir = f"temp_tts_{unique_id}"
    os.makedirs(temp_dir, exist_ok=True)

    # Unique final filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    output_dir = "tts_output"
    os.makedirs(output_dir, exist_ok=True)

    final_file = os.path.join(
        output_dir,
        f"Hinglish_TTS_{timestamp}_{unique_id}.mp3"
    )

    print("\n📖 Text prepare ho raha hai...")

    chunks = split_text(text)

    print(f"🧩 Total chunks: {len(chunks)}")
    print("🎙️ Speech generation start...\n")

    audio_files = []

    try:

        for i, chunk in enumerate(chunks, start=1):

            chunk_file = os.path.join(
                temp_dir,
                f"chunk_{i:04d}.mp3"
            )

            print(
                f"🔊 Chunk {i}/{len(chunks)} generate ho raha hai..."
            )

            communicate = edge_tts.Communicate(
                text=chunk,
                voice=voice,
                rate="+0%",
                pitch="+0Hz",
                volume="+0%"
            )

            await communicate.save(chunk_file)

            audio_files.append(chunk_file)

        print("\n🔗 Sab audio parts merge ho rahe hain...")

        success = merge_audio(audio_files, final_file)

        if success:
            print("\n" + "=" * 50)
            print("✅ SUCCESS!")
            print("=" * 50)
            print(f"📁 Audio saved at:")
            print(os.path.abspath(final_file))
            print("=" * 50)

        else:
            print("❌ Final audio create nahi ho saka.")

    finally:

        # Temporary files cleanup
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)


# ==============================
# MAIN
# ==============================

def main():

    print("\n" + "=" * 50)
    print("🎙️ HINGLISH / HINDI EDGE TTS")
    print("=" * 50)

    print("\nAvailable Voices:\n")

    for key, data in VOICES.items():
        print(
            f"{key}. {data['name']} "
            f"({data['voice']})"
        )

    choice = input("\nVoice choose karo [Default: 1]: ").strip()

    if choice not in VOICES:
        choice = "1"

    voice = VOICES[choice]["voice"]

    print(
        f"\n🎤 Selected: {VOICES[choice]['name']}"
    )

    print("\n" + "-" * 50)
    print("📝 Apna text paste karo.")
    print("⌨️  Complete hone ke baad:")
    print("Type karo: DONE")
    print("-" * 50 + "\n")

    lines = []

    while True:

        try:
            line = input()

            if line.strip() == "DONE":
                break

            lines.append(line)

        except EOFError:
            break

    text = "\n".join(lines).strip()

    if not text:
        print("\n❌ Text empty hai!")
        return

    word_count = len(text.split())

    print(
        f"\n📊 Total words: {word_count:,}"
    )

    try:
        asyncio.run(
            text_to_speech(text, voice)
        )

    except KeyboardInterrupt:
        print("\n\n⚠️ Process cancelled.")

    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()