# Overview

Tested Python versions: 3.14.x

The Pubsearch repository is a collection of functions to automate the management of the publication database of the excellence cluster ML4Q. `PI_collection.py` and `arxiv_checker.py` uses the [OpenAlex API](https://openalex.org/) to retrieve publication records of specific researchers and to search for arXiv papers to check whether an arXiv preprint has been published in a journal. `arxiv_checker.py` expects a excel sheet in /input and will produce a excel in /output. For future changes and planned features see [Roadmap](Roadmap.md).

### OpenAlex API

OpenAlex provides free API usage with certain daily limits:

- Anonymous usage: $0.10 per day, shared by users of the same network.
- Personal API key: $1.00 per day, free of charge.
- Additional usage can be purchased if required.

The cost depends on the type of API request. For example, a search request costs $0.001, whereas a list/filter request costs $0.0001.

**Recommendation:** Obtain a free personal API key to avoid sharing the anonymous usage budget with other users on your network. This is particularly relevant when using public university networks such as Eduroam.

See the [OpenAlex authentication documentation](https://help.openalex.org/api/authentication/) for details.

To use the API key you simply rename `.env.example` to `.env` and include your key after the equal sign.  

# Getting Started (WIP)
## 1. Installation
For a detailed installation guide please read [INSTALLATION_GUIDE](INSTALLATION_GUIDE.md). 

- Install Python
- Install Git
- Install Visual Studio Code


## 2. Clone the repository

Open the VS Code terminal and execute:

```bash
git clone https://github.com/klausoberhaeuser/pubsearch.git
cd pubsearch
```

This downloads the repository and moves the terminal into the project directory.

## 3. Set up the Python environment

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

## 4. Updating the repository

To obtain the latest version of Pubsearch, navigate to the project directory and execute:

```bash
git pull
```

This retrieves the latest changes from GitHub.

**Note:** Avoid modifying tracked project files directly unless you intend to contribute changes. Keep personal configuration and API keys separate from the shared repository.

# Functions

## Search
The `Scientist_Search.py` in [/src](/pubsearch/src/) has two main functions: First it can list all scientists registered as PIs and lets you choose one of them and will display their Name, ORCID ID and OpenAlex ID. Second it lets you search for one PI by their firstname, surename or alterantive names such as initials. To run the script you open `Scientist_Search.py` in VSCode and run it. The script is interactive and will ask you for inputs.