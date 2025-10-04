from whisper_integration.recorder import whisper_recorder

def main():
    print(" Starting Whisper live transcription into Neovim buffer...")
    whisper_recorder()

if __name__ == "__main__":
    main()
