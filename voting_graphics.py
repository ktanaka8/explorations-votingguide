import graphics
import state_level

WIDTH = 1440
HEIGHT = 800
win = graphics.GraphWin("Online Voter Guide",WIDTH, HEIGHT, autoflush=False)
        
def choices(state):
    bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/choices_page.png")
    bgImage.draw(win)
    input_box = graphics.Entry(graphics.Point(1118.8, 340), 20)
    input_box.setText("") 
    input_box.draw(win)
    win.getMouse()
    answer1 = input_box.getText()
    input_box.undraw()
    bgImage.undraw()
    state_level.get_state(state, answer1, WIDTH, HEIGHT, win)

def main():
    win.setCoords(0,0, WIDTH, HEIGHT)
    win.setBackground(graphics.color_rgb(254, 250, 224))
    StartingWin = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/StartingWin.png")
    StartingWin.draw(win)
    Startbutton = graphics.Image(graphics.Point(720, 133), "images/startButton.png")
    Startbutton.draw(win)
    
    while True:
        click_point = win.getMouse()
        button_x = abs(click_point.x - 720) < (350/2)
        button_y = abs(click_point.y - 133) < (85/2)
        clickStart = button_x and button_y
        
        if clickStart:
            StatePage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/next.png")
            StatePage.draw(win)
            ask_statebutton = graphics.Image(graphics.Point(720, 133), "images/find_statebutton.png")
            ask_statebutton.draw(win)
            StartingWin.undraw()
            Startbutton.undraw()
            
            
            while True:
                click_point = win.getMouse()
                button_x = abs(click_point.x - 720) < (700/2)
                button_y = abs(click_point.y - 133) < (85/2)
                clickStart = button_x and button_y
        
                if clickStart:
                    bgImage = graphics.Image(graphics.Point(WIDTH/2, HEIGHT/2), "images/get_state.png")
                    bgImage.draw(win)
                    StatePage.undraw()       
                    input_box = graphics.Entry(graphics.Point(522, 460), 20)
                    input_box.setText("") 
                    input_box.draw(win)
                    win.getMouse()
                    state1 = input_box.getText()
                    state = state1.capitalize()
                    state_level.state_checker(state, win)
                    input_box.undraw()
                    choices(state)
                        
if __name__ == "__main__":
    main()