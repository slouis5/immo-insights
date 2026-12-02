# immo-insights

Data analysis and machine learning project for real estate price prediction, featuring an interactive dashboard and a price estimation calculator for properties in SAN FRANCISCO, CALIFORNIA in United States of America. The project utilizes the RentCast API to fetch market and sales data for various ZIP codes in the city. An other city can be analyzed by replacing the `geodata.geojson` file in the `data/external/` folder with a new geojson file for the desired city and giving the city's name as a parameter in the `.env` file. The project is built using Python and includes Jupyter notebooks for data exploration and analysis.

## Project Structure

- `data/`: Contains raw and processed data files.
- `src/`: Contains codes for the project, including data processing and model training.

## Requirements

- Python 3.8 or higher
- An account on [RentCast](https://app.rentcast.io/app/api) to access the API for market and sales data.

### The data

- The zip codes used in for the API calls for the city (San Francisco by default here) are stored in `data/external/zip_codes.txt`.  
_If you want to use a different city, you can just replace the geojson file `geodata.geojson` in the same directory by yours, at the launch of the main.py, the `get_zip_codes.py` script will get the zipcodes automatically from the new geojson file. The script will create the `zip_codes.txt` file in the `data/external/` folder. If the script does not work for your geojson file, you can create the `zip_codes.txt` file manually with the zip codes of the city you want to analyze._

- The geographical data for the city of San Francisco is stored in `data/external/sf_zip_codes.geojson` and comes from the [San Francisco Open Data portal](https://data.sfgov.org/-/San-Francisco-ZIP-Codes/srq6-hmpi).

- The properties data for each ZIP code come from the [RentCast API](https://app.rentcast.io/app/api) and are stored in `data/raw/properties_data.json`.  

RentCast API access is not free, You can run it for free with your own RentCast API key, you can limit the number of API calls to 50 by setting the `FREE_API_CALL_LIMIT` variable in the `.env` file.  

**You have to verify pricing information at [https://developers.rentcast.io/reference/billing-and-pricing](https://developers.rentcast.io/reference/billing-and-pricing) befoore any API call**.

## How to run the project locally

1. Clone the repository to your local machine:

    ```bash
    git clone https://github.com/slouis5/immoinsights.git
    ```

2. Navigate to the project directory:

    ```bash
    cd immoinsights
    ```

3. Create a virtual environment (optional but recommended):

    ```bash
    python -m venv .venv
    ```

4. Activate the virtual environment:

    - On Windows:

    ```bash
    .venv\Scripts\activate
    ```

    - On macOS/Linux:

    ```bash
    source .venv/bin/activate
    ```

5. Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

6. Create a `.env` file in the project root directory and add your RentCast API key:

    ```bash
    cp .env.example .env
    ```

    Then, open the `.env` file and replace `YOUR_RENTCAST_API_KEY` with your actual API key.

7. Launch the project:

    ```bash
    python3 main.py
    ```

- You can run the project locally and access the dashboard at `http://localhost:8050` in your web browser. (Tests are not included in this version of the project.)

## Visit the project dashboard

- The current version of the dashboard is hosted here: [https://immoinsights.slouis.space/](https://immoinsights.slouis.space/).
