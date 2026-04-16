from js import document
class classmates:
    def __init__(self, name, section, fav_sub):
        self.name = name
        self.section = section
        self.fav_sub = fav_sub
    def introduce(self):
        return("Good day! I'm "+self.name+" from "+self.section+", and my favorite subject is "+self.fav_sub+".")

Classmates = [
    classmates("Mertina", "Emerald", "Math"),
    classmates("Venice", "Emerald", "English"),
    classmates("Dania", "Ruby", "Social Studies"),
    classmates("Ayumi", "Ruby", "Values Education"),
    classmates("Jem", "Emerald", "TLE"),
]
def show(event=None):
    output_div = document.getElementById("output")
    output_div.innerHTML = "" 
    for loops in Classmates:
        output_div.innerHTML += f"<p>{loops.introduce()}</p>"
def add_self(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("fav_sub").value

    new_c = classmates(name, section, subject)
    Classmates.append(new_c)
    message_div = document.getElementById("message")
    message_div.innerHTML = ""  
    message_div.innerHTML = f"Added {name} successfully!"