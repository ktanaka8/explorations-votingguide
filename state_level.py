import dictionaries
import graphics
import voting_graphics
import codecs

# create dictionaries of all the following CSVs
senators_states_list = dictionaries.senators_states("csv/senators_states.csv")
house_district_list = dictionaries.house_state_district("csv/hr_statedistrict.csv")
zip_district_list = dictionaries.zip_district("csv/zip_district.csv")
state_abbr_list = dictionaries.state_abbr("csv/state_abbr.csv")
governors_states_list = dictionaries.governor_state("csv/governor_state.csv")
registration_links_list = dictionaries.registration_links("csv/registration_links.csv")

def state_checker(state, WIDTH, HEIGHT, win):
    #list of all the states
    states = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "District of Columbia", "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"]
    if state in states:
        return
    while state not in states:
        state_error = graphics.Image(graphics.Point(767, 300), "images/state_error.png")
        state_error.draw(win)
        user = graphics.Entry(graphics.Point(522, 460), 20)
        user.setText("") 
        user.draw(win)
        win.getMouse()
        user.undraw()
        state_new = user.getText()
        state = state_new.capitalize()
        state_checker(state, WIDTH, HEIGHT, win)
        if state in states:
            user.undraw()
            choices(state, WIDTH, HEIGHT, win)
            
            
def choices(state, WIDTH, HEIGHT, win):
    bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/choices_page.png")
    bgImage.draw(win)
    input_box = graphics.Entry(graphics.Point(1118.8, 340), 20)
    input_box.setText("") 
    input_box.draw(win)
    win.getMouse()
    answer = input_box.getText()
    input_box.undraw()
    bgImage.undraw()
    get_state(state, answer, WIDTH, HEIGHT, win)
        
def get_state(state, answer, WIDTH, HEIGHT, win, autoflush = False):
    answer = answer.upper()
    while answer != ("F"):
        if answer == "A":
            #Display the image that says "Your governor is..."
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/governor.png")
            bgImage.draw(win)
            #Call the text of governor's name from CSV dictionary
            governor = graphics.Text(graphics.Point(1112.2, 511.9), f"{governors_states_list.get(state)}")
            governor.setSize(32)
            governor.setTextColor("white")
            governor.setFace("helvetica")
            governor.setStyle("bold")
            governor.draw(win)
            graphics.update(60)
            
        elif answer == "B":
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/senators.png")
            bgImage.draw(win)
            display_str = codecs.decode(f"{senators_states_list.get(state)}", "unicode_escape")
            senator = graphics.Text(graphics.Point(1112.2, 460.9), display_str)
            senator.setSize(32)
            senator.setTextColor("white")
            senator.setFace("helvetica")
            senator.setStyle("bold")
            senator.draw(win)
            graphics.update(60)
            
        elif answer == "C":
            #print website to find voter registration info
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/voter_registration.png")
            bgImage.draw(win)
            state_link = state.upper()
            link = graphics.Text(graphics.Point(1112.2, 510.8), f"{registration_links_list.get(state_link)}")
            link.setTextColor("white")
            link.setSize(32)
            link.setFace("helvetica")
            link.setStyle("bold")
            link.draw(win)
            graphics.update(60)
            
        elif answer == "D":
            #ask for user's zipcode
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/get_zip.png")
            bgImage.draw(win)
            zip1 = graphics.Entry(graphics.Point(1111.4,598.8), 20)
            zip1.setText("") 
            zip1.draw(win)
            win.getMouse()
            zip_code = zip1.getText()
            bgImage.undraw()
            zip1.undraw()
            
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/zip_code.png")
            bgImage.draw(win)
            code = graphics.Text(graphics.Point(1111.4, 598.8), f"{zip_district_list.get(zip_code)}")
            code.setSize(32)
            code.setTextColor("white")
            code.setFace("helvetica")
            code.setStyle("bold")
            code.draw(win)
            
            statedist = zip_district_list.get(zip_code)
            district = graphics.Text(graphics.Point(1111.4, 331.9), f"{house_district_list.get(statedist)}")
            district.setSize(32)
            district.setTextColor("white")
            district.setFace("helvetica")
            district.setStyle("bold")
            district.draw(win)
            
            
        elif answer == "E":
            bgImage = graphics.Image(graphics.Point(WIDTH/2, HEIGHT/2), "images/get_state.png")
            bgImage.draw(win)
            input_box = graphics.Entry(graphics.Point(522, 460), 20)
            input_box.setText("") 
            input_box.draw(win)
            win.getMouse()
            state1 = input_box.getText()
            state = state1.capitalize()
            state_checker(state, win, WIDTH, HEIGHT)
            input_box.undraw()
            choices(state, WIDTH, HEIGHT, win)
            answer_new.undraw
        answer_new = graphics.Entry(graphics.Point(1111.4,78.9), 20)
        answer_new.setText("") 
        answer_new.draw(win)
        win.getMouse()
        answer1 = answer_new.getText()
        answer_new.undraw()
        answer = answer1.upper()
        
        
    if answer == "F":
        bgImage = graphics.Image(graphics.Point(WIDTH/2, HEIGHT/2), "images/closing_page.png")
        bgImage.draw(win)
        Exitbutton = graphics.Image(graphics.Point(720, 133), "images/exit.png")
        Exitbutton.draw(win)
        while True:
            click_point = win.getMouse()
            button_x = abs(click_point.x - 720) < (350/2)
            button_y = abs(click_point.y - 133) < (85/2)
            clickStart = button_x and button_y
            
            if clickStart:
                graphics.win.close()
            
        
    