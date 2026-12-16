

# Country Explorer CLI



## Project Description

Country Explorer is a command-line application that retrieves country information from the REST Countries API.



## API Used

[REST Countries API](https://restcountries.com/)



The application retrieves country names, capitals, regions, and populations.



## Installation



1. Clone the repository.

2. Navigate to the `week-10/final-project` directory.

3. Install the required packages:



```bash

pip install -r requirements.txt

```



4. Set your REST Countries API key as an environment variable named `RESTCOUNTRIES_API_KEY`.

For Git Bash:

```bash
export RESTCOUNTRIES_API_KEY="YOUR_API_KEY_HERE"



## Running the Program



Run the following command:



```bash

python main.py

```



## CLI Features



- View all loaded countries.

- Search for a country by name.

- Filter countries by region.

- Handle invalid menu choices with helpful messages.

- Generate a population chart comparing world regions.


## Requirements

- Python 3

- requests

- matplotlib

- A REST Countries API key 


## Visualization

The bar chart answers the question: Which world regions have the largest combined population?

The chart groups countries by region and adds their population values to calculate a total for each region. It displays the results in billions.

The main takeaway is that Asia has the largest combined population, followed by Africa and the Americas.

I chose a bar chart because it makes comparing population totals across different regions straightforward and easy to understand.



## Video Demonstration

Watch the Country Explorer CLI project demonstration: [Country Explorer CLI — Video Demo](https://youtu.be/un_60nKrRRA)
