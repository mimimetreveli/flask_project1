from flask import Flask, render_template, request, redirect
app=Flask(__name__)

championships=[
    {
        "id": 1,
        "sport": "football",
        "title": "FIFA World Cup 2022",
        "winner": "Argentina",
        "runner_up": "France",
        "final_score": "3-3 (4-2 pens)",
        "final_match": {"team1": "Argentina", "team2": "France"},
        "semi_finals": [
            "Argentina beat Croatia (3-0)",
            "France beat Morocco (2-0)"
        ],
        "year": 2022,
        "img": "worldcup.jpg",
        "description": "A historic final where Argentina won on penalties after a 3-3 thriller."
    },
    {
        "id": 2,
        "sport": "basketball",
        "title": "NBA Finals 2023",
        "winner": "Denver Nuggets",
        "runner_up": "Miami Heat",
        "final_score": "4-1",
        "final_match": {"team1": "Denver Nuggets", "team2": "Miami Heat"},
        "semi_finals": [
            "Nuggets beat Lakers (4-0)",
            "Heat beat Celtics (4-3)"
        ],
        "year": 2023,
        "img": "nba.jpg",
        "description": "Denver dominated the finals and won their first NBA title."
    },
    {
        "id": 3,
        "sport": "tennis",
        "title": "Wimbledon 2023",
        "winner": "Carlos Alcaraz",
        "runner_up": "Novak Djokovic",
        "final_score": "3-2 sets",
        "final_match": {"team1": "Alcaraz", "team2": "Djokovic"},
        "semi_finals": [
            "Alcaraz beat Medvedev (3-1)",
            "Djokovic beat Sinner (3-0)"
        ],
        "year": 2023,
        "img": "tennis.jpg",
        "description": "Alcaraz stopped Djokovic in an epic five-set final."
    },
    {
        "id": 4,
        "sport": "football",
        "title": "UEFA Champions League 2023",
        "winner": "Manchester City",
        "runner_up": "Inter Milan",
        "final_score": "1-0",
        "final_match": {"team1": "Manchester City", "team2": "Inter Milan"},
        "semi_finals": [
            "Man City beat Real Madrid (5-1 agg)",
            "Inter beat AC Milan (3-0 agg)"
        ],
        "year": 2023,
        "img": "ucl.jpg",
        "description": "Man City completed a historic treble under Guardiola."
    },
    {
        "id": 5,
        "sport": "basketball",
        "title": "NBA Finals 2022",
        "winner": "Golden State Warriors",
        "runner_up": "Boston Celtics",
        "final_score": "4-2",
        "final_match": {"team1": "Warriors", "team2": "Celtics"},
        "semi_finals": [
            "Warriors beat Mavericks (4-1)",
            "Celtics beat Heat (4-3)"
        ],
        "year": 2022,
        "img": "warriors.jpg",
        "description": "Curry led the Warriors to another championship."
    },
    {
        "id": 6,
        "sport": "football",
        "title": "UEFA Euro 2020",
        "winner": "Italy",
        "runner_up": "England",
        "final_score": "1-1 (3-2 pens)",
        "final_match": {"team1": "Italy", "team2": "England"},
        "semi_finals": [
            "Italy beat Spain (4-2 pens)",
            "England beat Denmark (2-1)"
        ],
        "year": 2021,
        "img": "euro2020.jpg",
        "description": "Italy won the Euro after a dramatic penalty shootout at Wembley."
    },
    {
        "id": 7,
        "sport": "tennis",
        "title": "US Open 2023",
        "winner": "Novak Djokovic",
        "runner_up": "Daniil Medvedev",
        "final_score": "3-0 sets",
        "final_match": {"team1": "Djokovic", "team2": "Medvedev"},
        "semi_finals": [
            "Djokovic beat Shelton (3-0)",
            "Medvedev beat Alcaraz (3-1)"
        ],
        "year": 2023,
        "img": "usopen.jpg",
        "description": "Djokovic dominated the final and extended his Grand Slam legacy."
    }
]

@app.route("/")
def home():
    return render_template("index.html", championships=championships)

@app.route("/championship/<int:championship_id>")
def championship_details(championship_id):
    for c in championships:
        if c["id"]==championship_id:
            return render_template("details.html", c=c)
    return "Championship Not Found", 404

@app.route("/sport/<sport_name>")
def sport_page(sport_name):
    filtered=[c for c in championships if c["sport"]==sport_name]
    return render_template("sport.html", championships=filtered, sport=sport_name)

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)