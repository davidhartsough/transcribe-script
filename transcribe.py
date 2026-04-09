import whisper

INPUT_FILE = "recording.ogg"
MODEL_SIZE = "medium"
output_filename: str = INPUT_FILE.rsplit(".", 1)[0] + ".txt"

print(f"Transcribing {INPUT_FILE} to {output_filename}")

model = whisper.load_model(MODEL_SIZE)
result = model.transcribe(INPUT_FILE, verbose=False)
with open(output_filename, "w") as file:
  file.write(result["text"].strip())

print(f"Transcript saved to {output_filename}")
