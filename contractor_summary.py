class Contractor:
    def __init__(self, name, email, status, experience):
        self.name = name
        self.email = email.strip().lower()
        self.status = status
        self.experience = experience
    def is_active(self):
        return self.status == "active"
    def display(self):
        return f"{self.name} - {self.status} - {self.email}"
    
# Active contractors count
def count_active(contractors):
    count = 0
    for c in contractors:
        if c.is_active():
            count += 1
    return count

# Find contractors 
def find_contractor(contractors, name):
    for c in contractors:
        if c.name.lower() == name.lower():
            return c
    return None

# Average Experience
def average_experience(contractors):
    total = 0
    for c in contractors:
        total += c.experience
    return total / len(contractors)

# most experience
def most_experienced(contractors):
    best = contractors[0]
    for c in contractors:
        if c.experience > best.experience:
            best = c
    return best

# paese experience
def parse_experience(text):
    try:
        return int(text)
    except ValueError:
        return None
    
contractors = [
    Contractor("Ramesh", "Ramesh@gmail.com", "active", 5),
    Contractor("Anita", "  aNita@gmail.com", "inactive", 4),
    Contractor("Suresh", "suresh@gmail.com", "active", 6),
    Contractor("Ritika", "ritikA@gmail.com  ", "active", 8)
]   

# active names 
active_names = [
    c.name for c in contractors if c.is_active()
]

for c in contractors:
    # print(c.is_active)
    print(c.display())

print("Active contractors:", count_active(contractors))
print("Active names:", active_names)
result = find_contractor(contractors, "ritika")
print("Search result:", result.name if result else None)
print("Average experience:", average_experience(contractors))
print("Most experienced:", most_experienced(contractors).name)
print("Parsed experience:", parse_experience("seven"))