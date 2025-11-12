# Tech Challenge for Loam Bio

## My approach

For the problem, I saw this as a two-fold problem:

1. Creating a visualisation of a GeoJSON that is straightforward to understand and useful by non-technical users
2. Writing a web app which will create and display this visualisation

For (1), I wanted to create a visualisation that both showed what the paddock looks like in space, as well as 
some basic statistics (such as number of acres, number of paddocks for each project).  I have colour coded 
the table on the RHS of the plot to match with the colours on the LHS of the plot, so users can easily see 
how the statistics are linked to the paddocks.  Future things I would consider adding, if the information was 
available in the GeoJSON, are: 

- Total amount of carbon stored for each project
- Paddocks that are available for further projects
- Carbon increase over time for each project/paddock

For (2), I chose to use Flask to develop the web application, as I am most familiar with the Python 
language and am best placed to explain my logic within this language.


## How to run application

These instructions assume that someone has installed Python, either with Conda or another avenue.  They 
also assume that ```pip``` is installed along with Python. 

First, install requirements: 

```pip install -r requirements.txt```

to run the server:

```python -m flask --app paddockAnalyser run```