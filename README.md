# Mode of Operation

Currently, the code is run locally in Jupyter notebooks using a Python kernel within the Julia environment. The `.ipynb` notebook can be downloaded and executed in a similar environment.

Over the coming days and weeks, the project will gradually transition towards standalone Python scripts (`.py` files).

The project uses a dedicated Python virtual environment to ensure compatibility and isolate dependencies from other Python installations on the user's computer.

# Overview

Tested Python versions: 3.14.x

Pubsearch uses the [OpenAlex API](https://openalex.org/) to retrieve publication records of specific researchers and to search for arXiv papers. It can also check whether an arXiv preprint has subsequently been published in a journal.

### OpenAlex API

OpenAlex provides free API usage with certain daily limits:

- Anonymous usage: $0.10 per day, shared by users of the same network.
- Personal API key: $1.00 per day, free of charge.
- Additional usage can be purchased if required.

The cost depends on the type of API request. For example, a search request costs $0.001, whereas a list/filter request costs $0.0001.

**Recommendation:** Obtain a free personal API key to avoid sharing the anonymous usage budget with other users on your network. This is particularly relevant when using public university networks such as Eduroam.

See the [OpenAlex authentication documentation](https://help.openalex.org/api/authentication/) for details.

# Getting Started (WIP)

The following instructions currently describe the installation process for Windows.

## 1. Install Python

Navigate to https://www.python.org/ and download the latest Python Install Manager.

Open the downloaded installer. This will start the installation manager in the Windows terminal.

Follow the instructions:

- Allow path names longer than 260 characters by typing `y`.
- Install Python to PATH by typing `y`.
- Install the latest CPython version by typing `Y`.
- Decline viewing the online help by typing `N`.

Open a terminal by typing `cmd` into the Windows search bar and execute:

```cmd
python --version
```

If the terminal returns a Python version (e.g. `Python 3.14.x`), the installation was successful.

**Note:** The project should be tested with the Python versions specified in this README.

## 2. Install Git

Navigate to https://git-scm.com/ and download the latest version of Git for Windows.

Execute the downloaded installer and follow these recommendations:

- Accept the license terms.
- Select a destination or use the default location (`C:\Program Files\Git`).
- Select the default components.
- Choose whether to create a Start Menu shortcut.
- Select **Use Visual Studio Code as Git's default editor**.
- Select **Override the default branch name for new repositories** and enter `main`.
- Select the default option for adjusting your PATH environment.
- Select **Use bundled OpenSSH**.
- Select **Use the OpenSSL library**.
- Select **Checkout Windows-style, commit Unix-style line endings**.
- Select **Use MinTTY** as the default terminal.
- Select **Fast-forward or merge** (fast-forward only).
- Select **Git Credential Manager**.
- Enable file system caching.
- Proceed with the installation.

## 3. Install Visual Studio Code

Navigate to https://code.visualstudio.com/ and download the installer.

Execute the installer:

- Accept the license agreement.
- Select a destination or use the default location.
- Choose whether to create a Start Menu shortcut.
- Select the following additional tasks:
  - Create a desktop icon (optional).
  - Register Code as an editor for supported file types.
  - Add to PATH.
- Complete the installation.

Open VS Code and install the official **Python extension by Microsoft**:

1. Open the Extensions tab in the left sidebar.
2. Search for `Python`.
3. Install the extension published by Microsoft.

To verify that Python works, create a file called `test.py` containing:

```python
print("Hello World")
```

Click the triangular Run button in the upper-right corner of the editor. You should see `Hello World` in the output terminal.

To verify the Git installation, execute the following command in the VS Code terminal:

```bash
git --version
```

You should see something similar to:

```text
git version 2.56.1.windows.1
```

**Note:** You might need to restart VS Code before Git becomes accessible in its integrated terminal.

## 4. Clone the repository

Open the VS Code terminal and execute:

```bash
git clone https://github.com/klausoberhaeuser/pubsearch.git
cd pubsearch
```

This downloads the repository and moves the terminal into the project directory.

## 5. Set up the Python environment

The project uses a virtual environment to isolate all required Python packages and dependencies.

Open a cmd terminal in the project directory and execute:

```cmd
python -m venv --prompt pubsearch-env .venv
```

Activate the environment:

```cmd
.venv\Scripts\activate.bat
```

Once activated, the terminal should display `(pubsearch-env)` at the beginning of the command line.

Now install the required packages:

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

To test the enviornment execute in the cmd terminal:
```cmd
python --version
python -m pip list
python -c "import sys; print(sys.executable)"
```
Tha last comment should point to 
```
...\pubsearch\.venv\Scripts\python.exe
```




The environment is now ready to use.

**Important:** Always activate the virtual environment before running the project or installing additional packages.

## 6. Updating the repository

To obtain the latest version of Pubsearch, navigate to the project directory and execute:

```bash
git pull
```

This retrieves the latest changes from GitHub.

**Note:** Avoid modifying tracked project files directly unless you intend to contribute changes. Keep personal configuration and API keys separate from the shared repository.