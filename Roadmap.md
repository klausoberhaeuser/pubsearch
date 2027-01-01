# Roadmap
Here future features, in progress task and finished tasks will be documented

## Planned 


- [ ] data statement finder
- [ ] GUI
- [ ] full run vs selective run
- [ ] fail safes
- [ ] add sources and compare
## In Progress
- [ ] excel <-> json conversion
    - [ ] fail safe for when sheet header do not match
        - [ ] recognize DOI/Arxiv ID from urls    
- [ ] json pub cache
    - [ ] construct json
- [ ] cache openalex collections to json
    - [ ] construct json
## Finished
- [x] add openalex API key
- [x] arxiv_checker alpha version
- [x] installation guide
- [x] input -> ouput alpha version
- [x] convert person pubsearch into .py -> PI_collection.py
- [x] collect data of person for json
    - [x] collect ORCID
    - [x] collect openalex ID
    - [x] collect aliases
- [x] PIs to json
    - [x] construct json
- [x] search function in json (from difflib import get_close_matches)
    - [x] select from scientists.json
    - [x] list scientist.json
## Abandoned
- [ ] arxiv crawler: data unreliable, no method of identifying persons
