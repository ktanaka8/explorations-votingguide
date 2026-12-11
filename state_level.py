import dictionaries
import graphics
import webbrowser

# create dictionaries of all the following CSVs
senators_states_list = dictionaries.senators_states("csv/senators_states.csv")
house_district_list = dictionaries.house_state_district("csv/hr_statedistrict.csv")
zip_district_list = dictionaries.zip_district("csv/zip_district.csv")
state_abbr_list = dictionaries.state_abbr("csv/state_abbr.csv")
governors_states_list = dictionaries.governor_state("csv/governor_state.csv")
registration_links_list = dictionaries.registration_links("csv/registration_links.csv")
        
def get_state(state, answer1, WIDTH, HEIGHT, win, autoflush = False):
    answer = answer1.upper()
    while answer != ("F"):
        if answer == "A":
            #Display the image that says "Your governor is..."
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/governor.png")
            bgImage.draw(win)
            #Call the text of governor's name from CSV dictionary
            governor = graphics.Text(graphics.Point(1112.2, 511.9,), f"{governors_states_list.get(state)}")
            governor.setSize(32)
            governor.setTextColor("white")
            governor.setFace("helvetica")
            governor.setStyle("bold")
            governor.draw(win)
            graphics.update(60)
        elif answer == "B":
            bgImage = graphics.Image(graphics.Point(WIDTH/2,HEIGHT/2), "images/senators.png")
            bgImage.draw(win)
            senator = graphics.Text(graphics.Point(1112.2, 460.9), f"{senators_states_list.get(state)}")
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
            while True:
                click_point = win.getMouse()
                button_x = abs(click_point.x - 809.7) < (605/2)
                button_y = abs(click_point.y - 570) < (120.1/2)
                clickStart = button_x and button_y
        
                if clickStart:
                    webbrowser.open(f"{registration_links_list.get(state_link)}")
            graphics.update(60)
        elif answer == "D":
            #ask for user's zipcode
            zipcode = input("What is your zip code? ")
            get_district(zipcode)
        elif answer == "E":
            state1 = input("What state are you from? ")
            #capitalize the state to fit the format of the list of all 50 states
            state = state1.capitalize()
            #check the state entered is a valid answer
            state_checker(state)
   
def get_district(zipcode):
    print(f"You are located in {zip_district_list.get(zipcode)}")
    