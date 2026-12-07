import graphics

WIDTH = 1440
HEIGHT = 800

def main():
    win = graphics.GraphWin("Online Voter Guide",WIDTH,HEIGHT)
    win.setCoords(0,0, WIDTH, HEIGHT)
    win.setBackground(graphics.color_rgb(254, 250, 224))
    bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "StartingWin.png")
    bgImage.draw(win)
    Startbutton = graphics.Image(graphics.Point(720, 133), "startButton.png")
    Startbutton.draw(win)
    
    while True:
        click_point = win.getMouse()
        button_x = abs(click_point.x - 720) < (350/2)
        button_y = abs(click_point.y - 133) < (85/2)
        clickStart = button_x and button_y
        
        if clickStart:
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "next.png")
            bgImage.draw(win)
            ask_statebutton = graphics.Image(graphics.Point(720, 133), "find_statebutton.png")
            ask_statebutton.draw(win)
            
            while True:
                click_point = win.getMouse()
                button_x = abs(click_point.x - 720) < (700/2)
                button_y = abs(click_point.y - 133) < (85/2)
                clickStart = button_x and button_y
        
                if clickStart:
                    print("This works!")
    
if __name__ == "__main__":
    main()