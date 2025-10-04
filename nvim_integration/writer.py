import pynvim

nvim = pynvim.attach('socket', path='/tmp/nvim.sock')

def writer(text: str):
    row, col = nvim.current.window.cursor
    buf = nvim.current.buffer

    line_text = buf[row - 1]
    new_line = line_text[:col] + text + line_text[col:]
    buf[row - 1] = new_line

    nvim.current.window.cursor = (row, col + len(text))




