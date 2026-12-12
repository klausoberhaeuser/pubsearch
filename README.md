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


- guide
## Install VS Code
Go to https://code.visualstudio.com/ and download the installer and start it.
- accept License Agreement
- select destination location or keep the default
- TBD
- vs studio set up
## Set Up Python Environment
- create environment
- add needed packages



