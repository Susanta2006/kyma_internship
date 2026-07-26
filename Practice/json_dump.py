import json

data={
    "name": "Susanta",
    "age": 20
}

data["city"]="Agartala"

with open("data.json", "w") as f:
    json.dump(data, f, indent=4)