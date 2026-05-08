from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():

    # Read CSV
    df = pd.read_csv("data/raw/quotes.csv")

    # Get search query
    search_query = request.args.get("author")

    # Filter if search exists
    if search_query:

        df = df[
            df["Author"].str.contains(
                search_query,
                case=False,
                na=False
            )
        ]

    # Convert to dictionary
    quotes = df.to_dict(orient="records")

    return render_template(
        "index.html",
        quotes=quotes,
        search_query=search_query
    )

if __name__ == "__main__":
    app.run(debug=True)