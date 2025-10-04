import subprocess
import re

from nvim_integration.writer import writer

ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

cmd = "cd ~/whisper-cpp/ && ./build/bin/whisper-stream"

def whisper_recorder() -> int:
    try:
        process = subprocess.Popen(
            cmd,
            shell=True,
            stdout=subprocess.PIPE,
            text=True,        
            stderr=subprocess.STDOUT,  
            bufsize=1,
        )
    except FileNotFoundError as e:
        writer(f"Failed to start process: {e}")
        return 127

    if process.stdout is None:
        writer("Process started without stdout pipe; nothing to read.")
        if process.stderr is not None:
            err = process.stderr.read().strip()
            if err:
                writer(err)
        return process.wait()

    for line in process.stdout:
        if line:
            if line.startswith(" "):
                clean = ansi_escape.sub('', line)
                writer(clean.rstrip())

    if process.stderr is not None:
        err = process.stderr.read().strip()
        if err:
            writer(err)

    return process.wait()


