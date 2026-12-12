# Mode of Operation
At the moment the code is locally run within Julia in a notebook with a python kernel. The .ipynb can be downloaded and run inside a similar environment. In the coming days and weeks this will slowly transition to .py files and python scripts. The whole project will also be operated in an virtual environment for combability and dependancy reasons.

# Overview
The code uses the API of the database openalex.org to search for the collection of publications of specific persons or searches for ArXiv paper and check whether the paper has left its preprint status or not. Note that the API is not completely free (1 dollar per day and 0.001 dollar per API request) and uses on default your internet access point as API key. For public access points like Eduroam this might result exhausting the limit way quicker. You can sign up for free and use your personal key to prevent that. 

# Getting Started (TBD)
## Install Python
Navigate to https://www.python.org/ and download the latest python install manager. Open the downloaded file, this will start the manager inside the windows terminal. 
- Allow path names longer than 260 characters by typing `y`
- Install to PATH typing `y`
- Install latest CPython by typing `Y`
- Deny view online help with `N`

Now open a terminal by typing `cmd` into the windows search and type `python --version`. If it says Python 3.XX.XX you can proceed.

## Install Git
Navigate to https://git-scm.com/ and download the latest version and execute the .exe and follow the Setup 
- accept the license terms
- select a destination or click next (it will be installed in the default direction C:\Program Files\Git)
- select the default components
- choose if you want to create Start menu shortcut
- select **Use Visual Studio Code as Git's default editor**
- select override default branch with `main`
- select the default (middle) option
- select Use bundle OpenSSH
- select Use the OpenSSL library
- select Checkout Windows-style when using Windows and Checkout as-is when using Unix
- select the default terminal MinTTY
- select fast-forward only
- select Git Credential Manager
- select Enable file system caching
- press install
## Install VS Code
Go to https://code.visualstudio.com/ and download the installer and start it.
- accept License Agreement
- select destination location or keep the default
- choose if you want to create Start menu shortcut
- select Create a desktop icon, Register code as an editor for supported files and Add to PATH
- click install

Create a folder in which you will run the code and open the folder in VS Code. Click on Extension in the left bar and search for python. Install the python extension by Microsoft. Now run a quick test, create a file named test.py then copy:
```
print("hello world") 
```
In the top right corner of the files window is a triangular button which runs the code without using the terminal and you should see the output "hello world". In this terminal type ``git --version ``, you should see something similar to git version 2.56.1.windows.1. Note you might have to restart VS Code to access git via the terminal. 

## Using Git
First clone this repository by running the following code in the terminal
```
git clone https://github.com/klausoberhaeuser/pubsearch
```
## Set Up Python Environment
Create a virtual environment in which all packages and dependencies will be installed. Run in a powershell terminal:
```
python -m venv --prompt pubsearch-env .venv
```
And then run in a cmd terminal:
```
.venv\Scripts\activate.bat
```

Now we will install the packages
```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

- add needed packages



