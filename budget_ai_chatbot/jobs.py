import requests

APP_ID = "1693a940"
APP_KEY = "19307d538a51ee927742b8f3efcd3dc1"


def search_jobs(location):
    """
    Search nearby student jobs.
    """

    url = (
        "https://api.adzuna.com/v1/api/jobs/"
        "my/search/1"
    )

    parameters = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 5,
        "what": "part time student",
        "where": location
    }

    response = requests.get(
        url,
        params=parameters
    )

    data = response.json()

    return data.get("results", [])