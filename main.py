from pyscript import display 
from js import document


#START OF THE GRADE CALCULATOR CODE
def general_weighted_average(e):
    first_name = document.getElementById("input1").value #first and last name variables are where the string type data is inputted
    last_name = document.getElementById("input2").value
    #subject value grades start
    science = float(document.getElementById('input3').value)
    math = float(document.getElementById('input4').value)
    english = float(document.getElementById('input5').value)
    filipino = float(document.getElementById('input6').value)
    ict = float(document.getElementById('input7').value)
    pe = float(document.getElementById('input8').value)
    #subject value grades end

    #as used in the guidelines/guide, this part below is the calculation of the grades/numbers in the input values from the main html file
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1) #this part is for units (how much each subject contributes to the gwa)
    total_units = (5 * 3) + 3 + 2 + 1 
    gwa = weighted_sum / total_units #the final grade that appears in display and output5
    
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE'] #list type
    summary = f"""
    {subjects[0]}: {science:.2f}
    {subjects[1]}: {math:.2f}
    {subjects[2]}: {english:.2f}
    {subjects[3]}: {filipino:.2f}
    {subjects[4]}: {ict:.2f}
    {subjects[5]}: {pe:.2f}
        """
    #part where code is transmitted when button is pressed; all of the code above is calculated here below 
    display(f'Name: {first_name} {last_name}', target="student_info") #related to first and last name variables above
    #summary part is taken from the summary variable, and under the summary variable is indicated which subject from the subjects variable is taken in brackets
    #then the inputted values in the variables from lines 7 to 12 are rounded off to their respective subjects in this same summary variable
    display(summary, target='summary') #summary variable is the multiline string in line 20
    display(f'Your general weighted average is {gwa:.2f}', target='output5') 


#START OF THE CLUB INFORMATION CODE
#the following code is from the Skills Test. The dict below is a crucial part of the entire code and should no longer be changed lest the code results in error and malfunctions
clubs = { "CAC": { #dictionary within a dictionary for all the options/clubs; each first dict corresponds to an option value inside the index.html dropdownbox
    "name":"Communications and Arts Club", 
    "desc": "A club for writing and literature nerds", 
    "time": "Wed & Fri", 
    "location": "406", 
    "mod": "Ms. Yannis", 
    "number": "26",
    },
    "GLEE": {
    "name":"Glee Club", 
    "desc": "A club for those who want to sing their hearts out", 
    "time": "Mon & Fri", 
    "location": "Music Room", 
    "mod": "Mr. Martin", 
    "number": "30", 
    },
    "SOCSCI":{
    "name":"Social Science Club", 
    "desc": "A club for those who want to debate, learn, and talk about pressing issues in the world", 
    "time": "Thurs", 
    "location": "Room 409", 
    "mod": "Mr. Lim", 
    "number": "25",
    },
    "MATH": {
    "name":"Math Club", 
    "desc": "A club for those who want to compute and solve some problems", 
    "time": "Mon", 
    "location": "Room 404", 
    "mod": "Mr. Gabuya", 
    "number": "20", 
    }, 
    "SCI": {
    "name":"Science Club", 
    "desc": "A club for those who want to do some experiments and learn about the science behind our world", 
    "time": "Tues", 
    "location": "Room 404", 
    "mod": "Ms. Maramag", 
    "number": "15", 
    },
    "BAND": {
    "name":"Band Club", 
    "desc": "A club for those who want to jam it out", 
    "time": "Tues & Weds", 
    "location": "Band Room", 
    "mod": "Mr. Alumno", 
    "number": "30",
    },
    "" : {
    "name":" ", 
    "desc": " ", 
    "time": " ", 
    "location": " ", 
    "mod": " ", 
    "number": " ",
    },
}
#the below code is the event code that does all the computation/work which makes the message that appears
#selected_club gets from the index.html (connected to Dropdownbox in index.html) which is related to the option value of each club (ex: Glee = "GLEE")
#info = clubs.get(selected_club) --- based on what option value is chosen, it gets from the dictionary "clubs" variable
#output is for the messgae
#last line/line 78 is for the execution of the message through the div output1
def show_details(event):
    selected_club = document.getElementById("Dropdownbox").value
    info = clubs.get(selected_club)

    output = f"""
    Name: {info['name']}<br>
    Description: {info['desc']}<br>
    Time: {info['time']}<br>
    Location: {info['location']}<br>
    Moderator: {info['mod']}<br>
    Amount of Members: {info['number']}
    """
    document.getElementById("output1").innerHTML = output