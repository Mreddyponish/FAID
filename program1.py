# Program 1: Python Essentials - Files, APIs and JSON
# Only "requests" is imported. No json / csv modules needed.

import requests

# ---------- Step 1: read the CSV file ----------
students = []                              # list of dictionaries
file = open("students.csv")
lines = file.readlines()
file.close()

for line in lines[1:]:                     # skip the header line
    parts = line.strip().split(",")
    student = {
        "id": int(parts[0]),
        "name": parts[1],
        "marks": [int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])]
    }
    students.append(student)


# ---------- Step 2: functions for total and grade ----------
def get_total(marks):
    return sum(marks)


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


for s in students:
    s["total"] = get_total(s["marks"])
    s["percentage"] = s["total"] / 4          # 4 subjects, each out of 100
    s["grade"] = get_grade(s["percentage"])


# ---------- Step 3: fetch data from a public REST API ----------
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
    users = response.json()                   # parse the JSON response
    print("Data fetched from the API")
except Exception:
    # Sample JSON data used when the internet/API is not available
    print("API not reachable, using sample JSON data")
    users = [
        {"id": 1, "email": "sincere@april.biz", "address": {"city": "Gwenborough"}},
        {"id": 2, "email": "shanna@melissa.tv", "address": {"city": "Wisokyburgh"}},
        {"id": 3, "email": "nathan@yesenia.net", "address": {"city": "McKenziehaven"}},
        {"id": 4, "email": "julianne.oconner@kory.org", "address": {"city": "South Elvis"}},
        {"id": 5, "email": "lucio_hettinger@annie.ca", "address": {"city": "Roscoeview"}},
        {"id": 6, "email": "karley_dach@jasper.info", "address": {"city": "South Christy"}},
        {"id": 7, "email": "telly.hoeger@billy.biz", "address": {"city": "Howemouth"}},
        {"id": 8, "email": "sherwood@rosamond.me", "address": {"city": "Aliyaview"}},
        {"id": 9, "email": "chaim_mcdermott@dana.io", "address": {"city": "Bartholomebury"}},
        {"id": 10, "email": "rey.padberg@karina.biz", "address": {"city": "Lebsackbury"}},
    ]

# dictionary: user id -> (email, city)
user_info = {}
for u in users:
    user_info[u["id"]] = (u["email"], u["address"]["city"])

# ---------- Step 4: combine student data with API data ----------
for s in students:
    s["email"] = user_info[s["id"]][0]
    s["city"] = user_info[s["id"]][1]

# ---------- Step 5: save the combined result to a file ----------
out = open("combined_results.csv", "w")
out.write("id,name,total,percentage,grade,email,city\n")
for s in students:
    out.write(f"{s['id']},{s['name']},{s['total']},{s['percentage']},{s['grade']},{s['email']},{s['city']}\n")
out.close()
print("Saved to combined_results.csv\n")

# ---------- Step 6: show the result ----------
print("ID  Name            Total  Percentage  Grade  City")
print("-" * 58)
for s in students:
    print(f"{s['id']:<4}{s['name']:<16}{s['total']:<7}{s['percentage']:<12}{s['grade']:<7}{s['city']}")
