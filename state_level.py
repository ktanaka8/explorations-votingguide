import dictionaries

# create dictionaries of all the following CSVs
senators_states_list = dictionaries.senators_states("senators_states.csv")
house_district_list = dictionaries.house_state_district("hr_statedistrict.csv")
zip_district_list = dictionaries.zip_district("zip_district.csv")
state_abbr_list = dictionaries.state_abbr("state_abbr.csv")
governors_states_list = dictionaries.governor_state("governor_state.csv")
registration_links_list = dictionaries.registration_links("registration_links.csv")

#fixed choices that can be made by the user
choices = "(A) Governor\n(B) Senator\n(C) Voter registration info\n(D) District info\n(E) Look up a different state\n(F) Exit"

def state_checker(state):
    #list of all the states
    states = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "District of Columbia", "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"]
    if state not in states:
        state = input("Sorry, we couldn't find your state! Try typing it in again: ")
        
def get_state(state, answer):
    while answer != ("F"):
        if answer == "A":
            #print who the governor is for user-given state
            print(f"Your state governor is {governors_states_list.get(state)}.")
        elif answer == "B":
            #print the senators for user-given state
            print(f"Your state senators are {senators_states_list.get(state)}.")
        elif answer == "C":
            #print website to find voter registration info
            state_link = state.upper()
            print(f"Click this link to find out more about your state's voter registration information: {registration_links_list.get(state_link)}.")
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
        print()
        print(choices)
        user = input("Find my... ")
        answer = user.upper()

   
def get_district(zipcode):
    print(f"You are located in {zip_district_list.get(zipcode)}")
    

def main():
    state1 = input("What state are you from? ")
    state = state1.capitalize()
    state_checker(state)
    print(choices)
    user = input("Find my... ")
    answer = user.upper()
    get_state(state, answer)
    
if __name__ == "__main__":
    main()