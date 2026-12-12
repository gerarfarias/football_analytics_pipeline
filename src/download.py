import requests
import os
import pathlib

#-------------------------------------------------------------------------------------------------------------------------------------------------
def download_seasons(season):
        
        #IF EXISTS, SKIP
        filepath = f"raw_data/pl_{season}.csv"

        if os.path.isfile(filepath):
            print(f"Skipping {season} season, already downloaded")
            return

        #DOWNLOAD SEASON DATA
        url = f"https://football-data.co.uk/mmz4281/{season}/E0.csv"
        response = requests.get(url, timeout=15)
        print(url)

        print(response.status_code)

        #HANDLE CONNECTION ERRORS
        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            print(f"HTTP error occurred (status {e.response.status_code}): {e}")
            return False
        except requests.exceptions.Timeout:
            print("The request timed out.")
            return False
        except requests.exceptions.ConnectionError:
            print("Network connection failed.")
            return False
        except requests.exceptions.RequestException as e:
            # Catch-all for any other requests-related error (e.g., invalid URL)
            print(f"Request failed: {e}")
            return False

        #SEASON DATA CHECKPOINT    
        if response.status_code != 200:
            print(f"Failed to download {season} season data")
            return
        
        with open (f"raw_data/pl_{season}.csv", "wb") as f:
            f.write(response.content)

#-------------------------------------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    #seasons = ["1415","1516","1617","1718","1819","1920","2021","2122","2223","2324","2425","2526","999999"]

    #TAKE INPUT FROM USER
    seasons = input("Enter seasons to download (comma-separated, e.g., 1415,1516,1617): ")
    seasons = seasons.split(",")

    #LOOP THROUGH SEASONS AND CALL THE DOWNLOAD DATA

    for season in seasons:
            download_seasons(season)

    print("=== SEASONS SUCCESSFULLY DOWNLOADED INTO RAW_DATA ===")
