from flask import Flask, render_template, request
from google import genai

app = Flask(__name__)

API_KEY = "YOUR_API_KEY"

client = genai.Client(api_key=API_KEY)

@app.route("/", methods=["GET","POST"])
def home():

    if request.method == "POST":

        event_name = request.form["event_name"]
        date = request.form["event_date"]
        location = request.form["location"]

        prompt = f"""
        Create an event announcement.
        Event: {event_name}
        Date: {date}
        Location: {location}
        """

        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

            # API output (only stored or printed, not sent to browser)
            output = response.text

            print("Generated Announcement:")
            print(output)

        except Exception as e:
            print("API Error:", e)

        # Redirect to result page without output
        return render_template("result.html")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)