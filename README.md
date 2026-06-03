# CST8919 – Lab 1 Submission (DevOps: Security and Compliance)

## Student
- **Name:** Ilyas Zazai
- **Course:** CST8919 – DevOps: Security and Compliance
- **Lab:** Lab 1 – Flask Web Application Authentication with Auth0

---

## Demo Video
- **YouTube Link:** https://youtu.be/BpSxwocQIEg

---

## Submission Repository
This repository contains a Python Flask web application integrated with Auth0 for user authentication. The application supports login, logout, and access to a protected page after successful authentication.

---

## Lab Overview
In this lab, I created a Flask web application and connected it with Auth0 for authentication. The Flask app does not store or verify user passwords directly. Instead, it redirects users to Auth0, where login is handled securely.

The completed application includes:

- Flask web application running on `http://localhost:3000`
- Auth0 Universal Login integration
- Login and logout functionality
- A protected route that requires authentication
- Environment variable configuration using `.env`
- Safe example configuration using `.env.example`
- Git ignore rules to prevent secrets from being committed

---

## Architecture Overview

```text
User Browser
     |
     | Opens Flask app
     v
Flask Web Application
     |
     | Redirects user to login
     v
Auth0 Universal Login
     |
     | Authenticates user
     v
Auth0 Callback Redirect
     |
     | Sends user back to Flask
     v
Flask /callback Route
     |
     | Stores user session
     v
Protected Route /protected
```

---

## Authentication Flow

1. The user opens the Flask app at `http://localhost:3000`
2. The user clicks **Login**
3. The Flask app redirects the user to the Auth0 login page
4. The user logs in or signs up using email and password
5. Auth0 verifies the user identity
6. After successful authentication, Auth0 redirects the user back to `http://localhost:3000/callback`
7. The Flask app receives the authentication response
8. Flask stores the authenticated user in the session
9. The user can access the protected page at `http://localhost:3000/protected`
10. When the user logs out, the Flask session is cleared and the user is redirected back to the home page

---

## Auth0 Configuration

The Auth0 application was created as a **Regular Web Application**.

The following URLs were configured in Auth0:

- **Allowed Callback URLs:** `http://localhost:3000/callback`
- **Allowed Logout URLs:** `http://localhost:3000`
- **Allowed Web Origins:** `http://localhost:3000`

These URLs allow Auth0 to redirect the browser back to the local Flask application after login and logout.

---

## Secret and Environment Variable Management

The application uses a local `.env` file for configuration and secrets.

The `.env` file contains:

- `AUTH0_CLIENT_ID`
- `AUTH0_CLIENT_SECRET`
- `AUTH0_DOMAIN`
- `APP_SECRET_KEY`

The `.env` file is **not** committed to GitHub because it contains sensitive information. The repository includes `.env.example` to show the required variables without exposing real secrets.

**Example `.env.example`:**

```env
AUTH0_CLIENT_ID=your_auth0_client_id
AUTH0_CLIENT_SECRET=your_auth0_client_secret
AUTH0_DOMAIN=your_auth0_domain
APP_SECRET_KEY=your_random_flask_secret_key
```

The `.gitignore` file prevents local secrets and unnecessary files from being pushed:

```
.env
.venv/
__pycache__/
*.pyc
```

---

## Project Structure

```text
cst8919-lab1-auth0-flask/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## File Descriptions

### `app.py`
Main Flask application file. Contains the home page, login route, callback route, logout route, and protected route.

### `requirements.txt`
Contains the Python packages required to run the application.

### `.env.example`
Shows the required environment variables without exposing real secret values.

### `.gitignore`
Prevents sensitive files such as `.env` from being pushed to GitHub.

### `README.md`
Documents the lab setup, authentication flow, project structure, and testing process.

---

## Technologies Used

- Python
- Flask
- Auth0
- Authlib
- python-dotenv
- OAuth 2.0 / OpenID Connect
- Git and GitHub

---

## How to Run the Application Locally

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL_HERE
cd cst8919-lab1-auth0-flask
```

### 2. Create a Python virtual environment
```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment
```bash
source .venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Create the `.env` file
```bash
nano .env
```

Add the following values using your own Auth0 application settings:

```env
AUTH0_CLIENT_ID=your_auth0_client_id
AUTH0_CLIENT_SECRET=your_auth0_client_secret
AUTH0_DOMAIN=your_auth0_domain
APP_SECRET_KEY=your_random_flask_secret_key
```

> **Note:** The `AUTH0_DOMAIN` value should not include `https://` or a trailing slash.
>
> Correct example: `AUTH0_DOMAIN=dev-example.us.auth0.com`

### 6. Run the Flask application
```bash
python app.py
```

### 7. Open the app in a browser
```
http://localhost:3000
```

---

## Application Routes

| Route | Description |
|-------|-------------|
| `/` | Home page that shows login status |
| `/login` | Redirects the user to Auth0 login |
| `/callback` | Receives the authentication response from Auth0 |
| `/protected` | Protected page available only to logged-in users |
| `/logout` | Clears the session and logs the user out |

---

## Testing Completed

The following tests were completed:

- Flask application started successfully on port 3000
- Home page opened successfully
- Login button redirected to Auth0 Universal Login
- User was able to sign up or log in
- Auth0 redirected the user back to the Flask application
- Logged-in user information was displayed
- Protected page was accessible after login
- Logged-out users were redirected to login when trying to access the protected page
- Logout cleared the session successfully

---

## Security Notes

This lab demonstrates important security practices:

- The Flask app does not store user passwords
- Authentication is handled by Auth0
- Sensitive configuration is stored in `.env`
- The `.env` file is excluded from GitHub
- `.env.example` is used for safe documentation
- Callback and logout URLs are explicitly configured in Auth0
- The protected route checks authentication before allowing access

---

## Lessons Learned

This lab helped me understand how a web application can use an external identity provider for authentication. I learned how Flask redirects users to Auth0 for login, how Auth0 sends the user back to the callback route, and how Flask stores the authenticated user in the session.

I also learned the importance of secret management. Client secrets and application secret keys should not be hardcoded in source code or pushed to GitHub. They should be stored in environment variables and protected using `.gitignore`.

---

## Reflection

This lab gave me practical experience with authentication, session management, and protected routes in a Flask application. It also helped me understand the role of Auth0 as an identity provider.

The most important concept I learned is that the application does not need to manage passwords directly. Instead, the application trusts Auth0 to verify the user identity and then controls access based on the authenticated session.

This is useful in DevOps security and compliance because real applications need secure login, proper secret management, and controlled access to protected resources.

---

*AI is used for Documentation*


