from flask import Flask, render_template
from scrapers.naukri import fetch_naukri_jobs
from scrapers.indeed import fetch_indeed_jobs

app = Flask(__name__)

@app.route('/')
def home():
    jobs = []

    try:
        jobs.extend(fetch_naukri_jobs("AI QA Engineer"))
    except Exception as e:
        print("Naukri error:", e)

    try:
        jobs.extend(fetch_indeed_jobs("QA Automation Engineer"))
    except Exception as e:
        print("Indeed error:", e)

    return render_template("index.html", jobs=jobs)

if __name__ == "__main__":
    app.run(debug=True)