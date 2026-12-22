# Social Media API

A small REST API for creating posts and comments, built with FastAPI. Post and
comment data is stored in memory, so it resets when the application restarts.

## Requirements

- Windows with PowerShell
- [pyenv-win](https://pyenv-win.github.io/pyenv-win/) for managing Python versions

The project uses Python **3.12.8**, as specified in `.python-version`.

## Setup

### 1. Install pyenv-win

If `pyenv` is not installed, open PowerShell and run the official installer.
If PowerShell blocks the script, open PowerShell as Administrator and run this
command first. It changes the execution policy for all users on this machine:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine
```

Then run the installer:

```powershell
Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/pyenv-win/pyenv-win/master/pyenv-win/install-pyenv-win.ps1" -OutFile ".\install-pyenv-win.ps1"
.\install-pyenv-win.ps1
```

Close and reopen PowerShell (and VS Code, if you use it), then verify the
installation:

```powershell
pyenv --version
```

### 2. Install and select the project Python version

From the project directory, install Python 3.12.8 if it is not already
installed, then select it for this project:

```powershell
cd "C:\Users\Andres\Documents\Portfolio\socialmedia_api"
pyenv install 3.12.8
pyenv local 3.12.8
```

`pyenv local` uses the version in `.python-version` and writes that selection
for this project. If Python 3.12.8 is already installed, you can skip the
`pyenv install` command.

### 3. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, you can run the environment's Python
directly as `.\.venv\Scripts\python.exe` instead.

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
```

## Run the API

With the virtual environment active, start the development server:

```powershell
uvicorn main:app --reload
```

The API is available at <http://127.0.0.1:8000>. Interactive API documentation
is at <http://127.0.0.1:8000/docs>, with an alternative at
<http://127.0.0.1:8000/redoc>.

## API endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/posts` | List all posts |
| `POST` | `/post` | Create a post with a `body` |
| `POST` | `/comment` | Create a comment with a `body` and `post_id` |
| `GET` | `/post/{post_id}/comments` | List comments for a post |
| `GET` | `/post/{post_id}` | Get a post and its comments |

Example request to create a post:
```
http://localhost:8000/post
```

```json
{
  "body": "This is my first post"
}
```

## Run tests

```powershell
pytest
```

## Project layout

```text
.
├── main.py
├── models/
├── routers/
├── tests/
├── requirements.txt
├── requirements-dev.txt
└── .python-version
```
