# Kivi, paperi, sakset

Install the project and the browser used by the acceptance tests:

```sh
uv sync
uv run rfbrowser init
```

Run the web application on port 5001:

```sh
uv run python src/webapp.py
```

Open the application at <http://127.0.0.1:5001>.

The Robot Framework command starts and stops its own application instance:

```sh
uv run robot --outputdir results src/tests/acceptance.robot
```
