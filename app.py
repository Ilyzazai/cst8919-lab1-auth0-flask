import json
import os
from functools import wraps
from urllib.parse import quote_plus, urlencode

from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv
from flask import Flask, redirect, render_template_string, session, url_for


# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Flask uses this key to protect session cookies.
# Never hardcode this in real projects.
app.secret_key = os.getenv("APP_SECRET_KEY")


# Configure Auth0 OAuth client
oauth = OAuth(app)

oauth.register(
    "auth0",
    client_id=os.getenv("AUTH0_CLIENT_ID"),
    client_secret=os.getenv("AUTH0_CLIENT_SECRET"),
    client_kwargs={
        "scope": "openid profile email",
    },
    server_metadata_url=f"https://{os.getenv('AUTH0_DOMAIN')}/.well-known/openid-configuration",
)


def requires_auth(f):
    """
    This decorator protects routes.
    If the user is not logged in, send them to the login page.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user" not in session:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated


@app.route("/")
def home():
    user = session.get("user")

    return render_template_string(
        """
        <!DOCTYPE html>
        <html>
        <head>
            <title>CST8919 Lab 1 - Auth0 Flask App</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    margin: 40px;
                    background-color: #f5f7fa;
                }
                .container {
                    max-width: 800px;
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                }
                a {
                    display: inline-block;
                    margin: 8px 8px 8px 0;
                    padding: 10px 16px;
                    background: #0052cc;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                }
                a.logout {
                    background: #b00020;
                }
                pre {
                    background: #eeeeee;
                    padding: 15px;
                    overflow-x: auto;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>CST8919 Lab 1 - Flask Auth0 Authentication</h1>

                {% if user %}
                    <p><strong>Status:</strong> Logged in</p>
                    <p><strong>User:</strong> {{ user["userinfo"].get("name") }}</p>
                    <p><strong>Email:</strong> {{ user["userinfo"].get("email") }}</p>

                    <a href="/protected">Go to Protected Page</a>
                    <a class="logout" href="/logout">Logout</a>

                    <h3>User Profile from Auth0</h3>
                    <pre>{{ pretty_user }}</pre>
                {% else %}
                    <p><strong>Status:</strong> Not logged in</p>
                    <p>This app uses Auth0 to authenticate users securely.</p>

                    <a href="/login">Login</a>
                    <a href="/protected">Try Protected Page</a>
                {% endif %}
            </div>
        </body>
        </html>
        """,
        user=user,
        pretty_user=json.dumps(user, indent=4) if user else None,
    )


@app.route("/login")
def login():
    """
    Sends the user to Auth0 login page.
    After successful login, Auth0 redirects back to /callback.
    """
    return oauth.auth0.authorize_redirect(
        redirect_uri=url_for("callback", _external=True)
    )


@app.route("/callback")
def callback():
    """
    Auth0 sends the user back here after login.
    The app receives tokens and stores user info in Flask session.
    """
    token = oauth.auth0.authorize_access_token()
    session["user"] = token
    return redirect("/")


@app.route("/protected")
@requires_auth   # Before showing this page, check if the user is logged in.
def protected():
    user = session.get("user")

    return render_template_string(
        """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Protected Page</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    margin: 40px;
                    background-color: #f5f7fa;
                }
                .container {
                    max-width: 800px;
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                }
                a {
                    display: inline-block;
                    margin-top: 15px;
                    padding: 10px 16px;
                    background: #0052cc;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Protected Page</h1>
                <p>You can see this page because you are authenticated.</p>
                <p><strong>Name:</strong> {{ user["userinfo"].get("name") }}</p>
                <p><strong>Email:</strong> {{ user["userinfo"].get("email") }}</p>

                <a href="/">Back Home</a>
            </div>
        </body>
        </html>
        """,
        user=user,
    )


@app.route("/logout")
def logout():
    """
    Clears local Flask session and logs user out from Auth0.
    """
    session.clear()

    return redirect(
        "https://"
        + os.getenv("AUTH0_DOMAIN")
        + "/v2/logout?"
        + urlencode(
            {
                "returnTo": url_for("home", _external=True),
                "client_id": os.getenv("AUTH0_CLIENT_ID"),
            },
            quote_via=quote_plus,
        )
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
