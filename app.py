
from flask import Flask, jsonify, request
from jobfeed.feed import load, search
from flask_cors import CORS

app = Flask(__name__)


CORS(app, resources={
    r"/jobs": {
        "origins": [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "https://job-feed-starter-pied.vercel.app"
        ]
    }
})

@app.get("/jobs")
def get_jobs():
    try:
        jobs = load("data/jobs.json")

        city = request.args.get("city")
        query = request.args.get("q")

        fresher_param = request.args.get("fresher_only", "true").lower()
        fresher_only = fresher_param not in ("false", "0", "no")

        results = search(
            jobs,
            city=city,
            role_contains=query,
            fresher_only=fresher_only
        )

        return jsonify({
            "count": len(results),
            "jobs": results
        })

    except FileNotFoundError:
        return jsonify({"error": "Jobs data file not found"}), 500
    except (ValueError, TypeError) as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
