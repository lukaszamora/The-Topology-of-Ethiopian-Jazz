import os
from pydub import AudioSegment
from mutagen.id3 import ID3, error

INPUT_FOLDER = '/Users/lukas/Data Analysis/Topology-of-Ethio-Jazz/music'
OUTPUT_FOLDER = '/Users/lukas/Data Analysis/Topology-of-Ethio-Jazz/music-snippets'

SNIPPET_LENGTH_MS = 30 * 1000  # 30 seconds in milliseconds
LOG_FILE = os.path.join(OUTPUT_FOLDER, "failed_files.log")

def copy_id3_tags(src_file, dst_file):
    """Copy ID3 tags from src_file to dst_file, including pictures."""
    try:
        src_tags = ID3(src_file)
    except error:
        print(f"No ID3 tags found in {src_file}")
        return

    dst_tags = ID3()
    for tag in src_tags.values():
        dst_tags.add(tag)
    dst_tags.save(dst_file)

def process_file(file_path, output_folder, log_handle):
    try:
        print(f"Processing {file_path}")
        audio = AudioSegment.from_mp3(file_path)
        duration_ms = len(audio)

        start_ms = max(0, (duration_ms // 2) - (SNIPPET_LENGTH_MS // 2))
        end_ms = start_ms + SNIPPET_LENGTH_MS
        if end_ms > duration_ms:
            end_ms = duration_ms
            start_ms = end_ms - SNIPPET_LENGTH_MS if end_ms - SNIPPET_LENGTH_MS >= 0 else 0

        snippet = audio[start_ms:end_ms]

        base_name = os.path.basename(file_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(output_folder, f"{name}_snippet{ext}")

        snippet.export(output_path, format="mp3")

        copy_id3_tags(file_path, output_path)

    except Exception as e:
        print(f"Failed to process {file_path}: {e}")
        log_handle.write(f"{file_path} - {str(e)}\n")

def traverse_and_process(input_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    with open(LOG_FILE, 'w') as log_handle:
        for root, dirs, files in os.walk(input_folder):
            for file in files:
                if file.lower().endswith('.mp3'):
                    full_path = os.path.join(root, file)
                    process_file(full_path, output_folder, log_handle)

if __name__ == "__main__":
    traverse_and_process(INPUT_FOLDER, OUTPUT_FOLDER)
