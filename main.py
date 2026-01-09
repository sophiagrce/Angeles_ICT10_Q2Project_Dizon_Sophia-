from pyscript import document

def operation(event):
    gwa = document.getElementById("gwa")
    gwa.innerHTML = ""
    try:
        English = float(document.getElementById("num1").value)
        Math = float(document.getElementById("num2").value)
        Science = float(document.getElementById("num3").value)
        Filipino = float(document.getElementById("num4").value)
        PE = float(document.getElementById("num5").value)
        ICT = float(document.getElementById("num6").value)
    except Exception:
        document.getElementById("gwa").innerHTML = "GWA grades have not been input yet."
        return
    gwa = document.getElementById("gwa")
    calculate = (English + Math + Science + Filipino + PE + ICT) / 6
    result = f"GWA: {calculate:.2f}"
    gwa.innerHTML = result
    

def information(event):
    club = document.getElementById("club").value
    info_box = document.getElementById("info")
    output = document.getElementById("clubinfo")
    img = document.getElementById("clubpic")

    info_box.style.display = "block"

    if club == "choose" or club == "":
        output.innerText = "Please select a club to see its information."
        img.style.display = "none"

    elif club == "science":
        output.innerText = (
            "Science Club\n"
            "Explore experiments, competitions, and projects.\n"
            "Meeting Time: Wednesdays, 3:30 PM\n"
            "Location: Lab Room 101\n"
            "Advisor: Ms. Santos\n"
            "Number of Members: 25"
        )
  

    elif club == "arts":
        output.innerText = (
            "Arts Club\n"
            "Draw and create visual art projects together.\n"
            "Meeting Time: Tuesdays, 4:00 PM\n"
            "Location: Art Studio 2\n"
            "Advisor: Ms. Layug\n"
            "Number of Members: 20"
        )

    elif club == "debate":
        output.innerText = (
            "Debate Club\n"
            "Improve speaking and argument skills.\n"
            "Meeting Time: Thursdays, 3:45 PM\n"
            "Location: Room 203\n"
            "Advisor: Ms. Gatpolintan\n"
            "Number of Members: 18"
        )
    elif club == "music":
        output.innerText = (
            "Music Club\n"
            "Learn and perform music as a group.\n"
            "Meeting Time: Fridays, 4:00 PM\n"
            "Location: Music Room\n"
            "Advisor: Ms. Ferrer\n"
            "Number of Members: 22"
        )
    elif club == "literature":
        output.innerText = (
            "Literature Club\n"
            "Discuss books, stories, and literary events.\n"
            "Meeting Time: Mondays, 3:30 PM\n"
            "Location: Room 105\n"
            "Advisor: Ms. Alquizola\n"
            "Number of Members: 15"
        )