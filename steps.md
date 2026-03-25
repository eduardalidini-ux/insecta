1) Shkarkova datasetin e pilivesave nga GBIF, i filtruar sipas:
- Location: Albania
- Specieve: Odonata present in Albania (file path: insecta/insecta_dragonfly_albania_odonata_anisoptera/odonata_sipas_specieve.csv)

2) Shkarkimi i fotove
- Fillimisht krijojme nje virtual environment, per te instaluar modulet e python ne nje vend te vetem, meqe do perdorim nje script python per t'i 
shkarkuar fotot. 
Tek terminal, root folder:

```
python -m venv venv

```

Aktivizojme virtual environment: (linux + macos)

```
source venv/bin/activate

```

(windows powershell):

```
.venv\Scripts\Activate.ps1

```

- krijojme nje file te ri "requirements.txt"
- instalojme modulin e python "pandas" per manipulimin e file-ve csv:

```
pip install pandas

```
- sa here duam te bejme freeze modulet e instaluara:
```
pip freeze > requirements.txt

```

- Krijojme nje file te ri "image_downloader.py"
importojme modulin e pandas si pd dhe modulin e csv:

```python
import pandas as pd
import csv
```

Lexojme multimedia.csv dhe occurrence.csv file ne dataframe:
```python
#ketu perdorim metoden e pandas 'read_csv' per te lexuar text file qe kemi ne root, me pas perdorim parametrin 'sep=\t' sepse elementet e txt file jane te ndara
#me tab. Dhe parametri 'low_memory=False' qe ta lexoje te gjithe txt file te gjithen njeheresh dhe te percaktoje data type te seciles kollone
multimedia_csv = pd.read_csv('./GBIF_insecta_dragonfly_albania_odonata_anisoptera/multimedia.txt', sep='\t', low_memory=False)
#ketu perdorim metoden '.fillna()', per te zevendesuar te gjitha vlerat NaN me string bosh ''
multimedia_csv = multimedia_csv.fillna('')
# Ruajmë DataFrame-in e procesuar në një skedar të ri '.csv'. 
# 'index=False' shërben që të mos shtohet një kolonë shtesë për numrat e rreshtave, 
# ndërsa 'quoting=csv.QUOTE_MINIMAL' siguron që thonjëzat të përdoren vetëm kur është e nevojshme (p.sh. kur ka presje brenda tekstit)
multimedia_csv.to_csv('multimedia.csv', index=False, quoting=csv.QUOTE_MINIMAL)
# Printojmë një mesazh konfirmimi që tregon numrin total të rreshtave që u procesuan me sukses
print(f"Processed {len(multimedia_csv)} multimedia rows.")
```

```python
#ketu perdorim metoden e pandas 'read_csv' per te lexuar text file qe kemi ne root, me pas perdorim parametrin 'sep=\t' sepse elementet e txt file jane te ndara
#me tab. Dhe parametri 'low_memory=False' qe ta lexoje te gjithe txt file te gjithen njeheresh dhe te percaktoje data type te seciles kollone
occurrence_csv = pd.read_csv('./GBIF_insecta_dragonfly_albania_odonata_anisoptera/occurrence.txt', sep='\t', low_memory=False)
#ketu perdorim metoden '.fillna()' per te zevendesuar te gjitha vlerat NaN me string bosh ''
occurrence_csv = occurrence_csv.fillna('')
#ketu perdorim metoden '.to_csv()' per te eksportuar të dhënat e filtruara në skedarin 'occurrence.csv', pa përfshirë indeksin e rreshtave 
# dhe duke perdorur 'quoting=csv.QUOTE_MINIMAL', thonjëzat përdoren vetëm kur është e nevojshme (p.sh. kur ka presje brenda tekstit)
occurrence_csv.to_csv("occurrence.csv", index=False, quoting=csv.QUOTE_MINIMAL)
#Printojmë një mesazh konfirmimi që tregon numrin total të rreshtave që u procesuan me sukses
print(f"Processed {len(occurrence_csv)} occurrence rows.")
```

- Bashkimi i të dhënave (merge)
```python
# Përdorim metoden 'pd.merge()' për të bashkuar dy DataFrame bazuar në kolonën 'gbifID'
# Nga multimedia marrim vetëm 'gbifID' dhe 'identifier' (URL e fotos)
# Nga occurrence marrim 'gbifID', koordinatat dhe emrin shkencor të specieve
merged_df = pd.merge(
    multimedia_csv[['gbifID', 'identifier']], # Marrim ID, URL 
    occurrence_csv[['gbifID', 'decimalLatitude', 'decimalLongitude', 'verbatimScientificName']], # Marrim ID, koordinatat dhe llojin e specieve
    on='gbifID' # I bashkojme tek ID
)
# Ruajmë DataFrame e bashkuar në skedarin 'merged_data.csv'
merged_df.to_csv("merged_data.csv", index=False)
print(f"Processed {len(merged_df)} merged rows.")
```

- Shkarkimi i fotove dhe organizimi në folder sipas specieve
```python
import os  # Importojmë modulin 'os' 
import requests  # Importojmë modulin 'requests'

# Krijojme nje folder 'images' dhe nje subfolder per secilen specie
root_folder = "images"  # Emrin i folderit kryesor ku do të ruhen të gjitha fotot
if not os.path.exists(root_folder):  # Kontrollojmë nëse folderi 'images' nuk ekziston
    os.makedirs(root_folder, exist_ok=True)  # Krijojmë folderin 'images' nëse nuk ekziston

# Iterojme per secilen rresht në merged_df dhe shkarkojme fotot
for index, row in merged_df.iterrows():  # Për çdo rresht në DataFrame e bashkuar
    species_name = str(row['verbatimScientificName']).strip()  # Marrim emrin e specieve dhe heqim hapsirat bosh
    url = row['identifier']  # Marrim URL-në e fotos nga kolona 'identifier'

    # Krijojme nje subfolder per secilen specie
    species_folder = os.path.join(root_folder, species_name)  # Krijojmë path-in për folderin e specieve
    if not os.path.exists(species_folder):  # Kontrollojmë nëse folderi i specieve nuk ekziston
        os.makedirs(species_folder, exist_ok=True)  # Krijojmë folderin për specien nëse nuk ekziston

    # Shkarkojme fotot
    filename = f"{row['gbifID']}.jpg"  # Krijojmë emrin e file-it duke përdorur GBIF ID-në
    filepath = os.path.join(species_folder, filename)  # Krijojmë path-in e plotë të file-it

    try:  # Përdorim try-except 
        response = requests.get(url, timeout=15)  # Bëjmë HTTP GET request për të shkarkuar foton (timeout 15 sekonda)
        if response.status_code == 200:  # Kontrollojmë nëse request u bë me sukses (status code 200 = OK)
            with open(filepath, 'wb') as f:  # Hapim file-in në modalitetin shkrim binary ('wb')
                f.write(response.content)  # Shkruajmë përmbajtjen e fotos (bytes) në file
                print(f"Downloaded: {filename}")  # Printojmë mesazh konfirmimi për shkarkimin e suksesshëm
    except Exception as e:  # Nëse ndodh ndonjë gabim gjatë shkarkimit
        print(f"Error downloading {url}: {e}")  # Printojmë mesazh gabimi me URL dhe arsyen
```

- Ekzekutimi i script-it
```bash
python python_scripts/image_downloader.py
```
-Presim kohen e nevojshme per shkarkimin e te gjitha fotove.



