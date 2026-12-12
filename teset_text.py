from graphics import *

win = GraphWin("Example", 400, 300)

# 1. Dictionary value containing \n
info = {
    "message": "Line one\nLine two\nLine three"
}

# 2. Interpolate inside curly brackets using an f-string
display_text = Text(Point(200, 150), f"{info['message']}")
display_text.draw(win)

win.getMouse()
win.close()
