# City Clustering

Can we cluster cities based on various socio-economic data and recover their countries? This project applies 2 machine learning clustering algorithms (DBSCAN and KMeans) and provides visualization through interactive Folium maps saved as .html files using Voronoi cells for the cities. This task proves to be very difficult and this project should rather be seen as an instructive exercise for me.

## Installation

```bash
cd 'YOUR_PROJECT_PATH'
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Acknowledgements

This project uses (and downloads) the [GHS-UCDB R2024A - GHS Urban Centre Database 2025](https://data.jrc.ec.europa.eu/dataset/1a338be6-7eaf-480c-9664-3a8ade88cbcd) dataset. 

Credits to:
Mari Rivero, Ines;  Melchiorri, Michele;  Florio, Pietro;  Schiavina, Marcello;  Goch, Katarzyna;  Politis, Panagiotis;  Uhl, Johannes H;  Pesaresi, Martino;  Maffenini, Luca;  Sulis, Patrizia;  Crippa, Monica;  Guizzardi, Diego;  Pisoni, Enrico;  Belis, Claudio;  Jacome Felix Oom, Duarte;  Branco, Alfredo;  Mwaniki, Dennis;  Kochulem, Edwin;  Githira, Daniel;  Carioli, Alessandra;   Ehrlich, Daniele;  Tommasi, Pierpaolo;  Kemper, Thomas;  Dijkstra, Lewis (2026): GHS-UCDB R2024A - GHS Urban Centre Database 2025. European Commission, Joint Research Centre [Dataset] doi: 10.2905/JRC.05RDPR0; 10.2905/1a338be6-7eaf-480c-9664-3a8ade88cbcd PID: http://data.europa.eu/89h/1a338be6-7eaf-480c-9664-3a8ade88cbcd