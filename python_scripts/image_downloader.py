import pandas as pd
import csv
import os
import requests

# Lexo file multimedia.csv ne nje dataframe
multimedia_csv = pd.read_csv('./GBIF_insecta_dragonfly_albania_odonata_anisoptera/multimedia.txt', sep='\t', low_memory=False)
multimedia_csv = multimedia_csv.fillna('')
multimedia_csv.to_csv('multimedia.csv', index=False, quoting=csv.QUOTE_MINIMAL)
print(f"Processed {len(multimedia_csv)} multimedia rows.")

#Lexo file occurrences.csv
occurrence_csv = pd.read_csv('./GBIF_insecta_dragonfly_albania_odonata_anisoptera/occurrence.txt', sep='\t', low_memory=False)
occurrence_csv = occurrence_csv.fillna('')
occurrence_csv.to_csv("occurrence.csv", index=False, quoting=csv.QUOTE_MINIMAL)
print(f"Processed {len(occurrence_csv)} occurrence rows.")


merged_df = pd.merge(
    multimedia_csv[['gbifID', 'identifier']], # Marrim ID, URL 
    occurrence_csv[['gbifID', 'decimalLatitude', 'decimalLongitude', 'verbatimScientificName']], # Marrim ID dhe koordinatat dhe llojin e specieve
    on='gbifID' # I bashkojme tek ID
)
merged_df.to_csv("merged_data.csv", index=False)
print(f"Processed {len(merged_df)} merged rows.")


# Krijojme nje folder 'images' dhe nje subfolder per secilen specie
root_folder = "images"
if not os.path.exists(root_folder):
    os.makedirs(root_folder, exist_ok=True)

# iterojme per secilen specie dhe shkarkojme fotot, duke i ruajtur ne subfolderin e species perkatese
for index, row in merged_df.iterrows():
    species_name = str(row['verbatimScientificName']).strip()
    url = row['identifier']

# krijojme nje subfolder per secilen specie
    species_folder = os.path.join(root_folder, species_name)
    if not os.path.exists(species_folder):
        os.makedirs(species_folder, exist_ok=True)

#shkarkojme fotot
    filename = f"{row['gbifID']}.jpg"
    filepath = os.path.join(species_folder, filename)

    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                f.write(response.content)
                print(f"Downloaded: {filename}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

