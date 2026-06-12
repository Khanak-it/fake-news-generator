from flask import Flask, jsonify, request
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

# 📊 Track category usage
category_count = {
    "bollywood": 0,
    "cricket": 0,
    "politics": 0,
    "all": 0
}

# 🧠 Data
data = {
    "bollywood": {
        "subjects": ["Shahrukh Khan", "Alia Bhatt", "Shraddha Kapoor", "Varun Dhawan","Salman Khan"],
        "actions": ["launches", "dances with", "Washing cloths","celebrates", "Studies", "feed the dogs", "new movies with aliance"],
        "places": ["in Bollywood", "on movie set", "at filmfare","At India Gate", "At parliament", "At shrilanka", "at Moon"]
    },
    "cricket": {
        "subjects": ["MS Dhoni", "Virat Kohli", "Rohit Sharma","KL Rahul", "Anushka Sharma", "Surya's wife", "Jassi urff Jasprit Bumrah"],
        "actions": ["hits", "breaks record", "celebrates", "miss century by 99 runs", "having lunch with Jay shah", "clean bowled the stumpus", "dance on DJ by Sachin sir"],
        "places": ["during IPL", "at stadium", "in World Cup", "at it's home ground", "wankhede stadium", "Marin drives", "at Dharmashala", "at virat's hotel"]
    },
    "politics": {
        "subjects": ["PM Modi", "Rahul Gandhi", "Amit Shah", "Jay Shah", "Ajit devol", "Nirmal sitaraman", "Dropati murmur"],
        "actions": ["announces lockdown of dogs and cats", "debates for deleting dhruv rathee videos", "launches fighter plans for pakistan", "take lunch with Dhurandhar star cast", "announce war with doramone's robort army", ""],
        "places": ["in Parliament", "at rally", "in Delhi", "in goa", "at ambanis antiliya", "at lal kila", "in Kashmir", "on Youtube" ]
    },
    "all": {
        "subjects": ["A cat", "A monkey", "A robot"],
        "actions": ["eats", "runs", "declares war on"],
        "places": ["in Mumbai", "in space", "on road"]
    }
}

# 🔥 Generate headline
def generate_headline(category):
    if category not in data:
        category = "all"

    category_count[category] += 1

    subject = random.choice(data[category]["subjects"])
    action = random.choice(data[category]["actions"])
    place = random.choice(data[category]["places"])

    return f"BREAKING NEWS: {subject} {action} {place}"

# 🌐 API: headline
@app.route("/headline")
def get_headline():
    category = request.args.get("category", "all")
    return jsonify({
        "headline": generate_headline(category),
        "category": category
    })

# 📊 API: trending
@app.route("/trending")
def trending():
    top = max(category_count, key=category_count.get)
    return jsonify({
        "trending": top,
        "stats": category_count
    })

# 🚀 Run
if __name__ == "__main__":
    app.run(debug=True)