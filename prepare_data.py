import requests
import zipfile
import io
import os
import pandas as pd
import geopandas as gpd


def download_full_dataset():
    os.makedirs('data', exist_ok=True)

    if not (os.path.exists('data/GHS_UCDB_GLOBE_R2024A.xlsx') and os.path.exists('data/GHS_UCDB_GLOBE_R2024A.gpkg')):
        print('Downloading data...')
        url = 'https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_UCDB_GLOBE_R2024A/GHS_UCDB_GLOBE_R2024A/V1-1/GHS_UCDB_GLOBE_R2024A_V1_1.zip'

        response = requests.get(url)
        response.raise_for_status()

        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            z.extractall('data/')

    else:
        print('Data already downloaded.')


def prepare_dataframe():

    categories = {
        'GENERAL_CHARACTERISTICS' : [
            ('City Name', 'GC_UCN_MAI_2025'),
            ('Country Name', 'GC_CNT_GAD_2025'),
            ('World Bank Income Group', 'GC_DEV_WIG_2025'),
            ('Area [km2]', 'GC_UCA_KM2_2025'),
            ('Population (2025)', 'GC_POP_TOT_2025'),
            ('Capital', 'GC_UCM_CAP'),
            ],
        'GHSL' : [
            ('Total Built-Up Surface [m2]', 'GH_BUS_TOT_2025'),
            ('Residential Built-Up Surface [m2]', 'GH_BUS_RES_2025'),
            ('Non-Residential Built-Up Surface [m2]', 'GH_BUS_NRE_2025'),
            ('Total Built-Up Volume [m3]', 'GH_BUV_TOT_2025'),
            ('Residential Built-Up Volume [m3]', 'GH_BUV_RES_2025'),
            ('Non-Residential Built-Up Volume [m3]', 'GH_BUV_NRE_2025'),
            ('Population (2020)', 'GH_POP_TOT_2020')
            ],
        'EMISSIONS' : [
            ('CO2 Per Capita [Ton/Year/Person]', 'EM_CO2_PEC_2020'),
            ('GHG Per Capita [Ton/Year/Person]', 'EM_GHG_PEC_2020'),
            ('NOx Per Capita [Ton/Year/Person]', 'EM_NOX_PEC_2020'),
            ('PM2 Per Capita [Ton/Year/Person]', 'EM_PM2_PEC_2020')
            ],
        'GEOGRAPHY' : [
            ('Elevation [m]', 'GE_ELV_AVG_2025')
            ],
        'GREENNESS' : [
            ('Share Of High Green Area In BU Area', 'GR_SHB_HGR_2025'),
            ('Share Of Green Area In BU Area', 'GR_SHB_GRN_2025')
            ],
        'HAZARD_RISK' : [
            ('# Of "violence against civilians"', 'HZ_CON_VAC_2020'),
            ('# Of "battles"', 'HZ_CON_BAT_2020'),
            ('# Of "Strategic Developments"', 'HZ_CON_SDV_2020'),
            ('# Of "riots"', 'HZ_CON_RIO_2020'),
            ('# Of "protests"', 'HZ_CON_PRO_2020'),
            ('# Of "explosions or remote violence"', 'HZ_CON_ERV_2020'),
            ('Total # Of fatalities', 'HZ_CON_FAT_2020')
            ],
        # 'HEALTH' : [
        #     ('# Of Hospitals Per Capita', 'HL_FPC_HOS_2025'),
        #     ('# Of Pharmacies Per Capita', 'HL_FPC_PHA_2025'),
        #     ('# Of Hospitals Per km2', 'HL_FDE_HOS_2024'),
        #     ('# Of Pharmacies Per km2', 'HL_FDE_PHA_2024')
        #     ],
        'INFRASTRUCTURES' : [
            ('CISI All', 'IN_CIS_ALL_2020'),
            ('CISI Energy', 'IN_CIS_ENE_2020'),
            ('CISI Transport', 'IN_CIS_TRA_2020'),
            ('CISI Water', 'IN_CIS_WAT_2020'),
            ('CISI Waste', 'IN_CIS_WAS_2020'),
            ('CISI Telecommunication', 'IN_CIS_TEL_2020'),
            ('CISI Health', 'IN_CIS_HEA_2020'),
            ('CISI Education', 'IN_CIS_EDU_2020')
            ],
        'SOCIOECONOMIC' : [
            ('Total GDP (PPP)', 'SC_GDP_SUM_2020'),
            ('Human Development Index', 'SC_SEC_HDI_2020'),
            ('Gender Development Index', 'SC_SEC_GDI_2020'),
            ('Life Expectancy (All)', 'SC_SEC_LET_2020'),
            ('Life Expectancy (Female)', 'SC_SEC_LEF_2020'),
            ('Life Expectancy (Male)', 'SC_SEC_LEM_2020'),
            ('Mean Years Of Schooling (All)', 'SC_SEC_SYT_2020'),
            ('Mean Years Of Schooling (Female)', 'SC_SEC_SYF_2020'),
            ('Mean Years Of Schooling (Male)', 'SC_SEC_SYM_2020'),
            ('Share Of Female Population', 'SC_SEC_PCF_2020'),
            ('Share Of Male Population', 'SC_SEC_PCM_2020'),
            ('Share Of Young Population (0-14 Years)', 'SC_SEC_PCY_2020'),
            ('Share Of Adult Population (15-64 Years)', 'SC_SEC_PCA_2020'),
            ('Share Of Old Population (65+ Years)', 'SC_SEC_PCO_2020'),
            ]
    }

    if not os.path.exists('data/extracted_data.gpkg'):
        print('Preparing data...')

        dfs = []
        for key in categories.keys():
            new_columns = [tup[0] for tup in categories[key]]
            old_columns = [tup[1] for tup in categories[key]]

            df = pd.read_excel('data/GHS_UCDB_GLOBE_R2024A.xlsx', sheet_name=key, usecols=old_columns)
            df = df[old_columns]
            df.columns = new_columns

            dfs.append(df)

        df = pd.concat(dfs, axis=1)
        df['GDP Per Capita (PPP)'] = df['Total GDP (PPP)']/df['Population (2020)']
        df['# Of "violence against civilians" Per Capita'] = df['# Of "violence against civilians"']/df['Population (2020)']
        df['# Of "battles" Per Capita'] = df['# Of "battles"']/df['Population (2020)']
        df['# Of "Strategic Developments" Per Capita'] = df['# Of "Strategic Developments"']/df['Population (2020)']
        df['# Of "riots" Per Capita'] = df['# Of "riots"']/df['Population (2020)']
        df['# Of "protests" Per Capita'] = df['# Of "protests"']/df['Population (2020)']
        df['# Of "explosions or remote violence" Per Capita'] = df['# Of "explosions or remote violence"']/df['Population (2020)']
        df['Total # Of fatalities Per Capita'] = df['Total # Of fatalities']/df['Population (2020)']
        df['Share Of Built-Up Surface'] = df['Total Built-Up Surface [m2]']/1000/1000/df['Area [km2]']
        df['Share Of Residential Built-Up Surface'] = df['Residential Built-Up Surface [m2]']/1000/1000/df['Area [km2]']
        df['Share Of Non-Residential Built-Up Surface'] = df['Non-Residential Built-Up Surface [m2]']/1000/1000/df['Area [km2]']
        df['Share Of Total Built-Up Volume [m]'] = df['Total Built-Up Volume [m3]']/1000/1000/df['Area [km2]']
        df['Share Of Residential Built-Up Volume [m]'] = df['Residential Built-Up Volume [m3]']/1000/1000/df['Area [km2]']
        df['Share Of Non-Residential Built-Up Volume [m]'] = df['Non-Residential Built-Up Volume [m3]']/1000/1000/df['Area [km2]']

        df[df.columns[18:20]] = df[df.columns[18:20]].replace('-', pd.NA).astype('Float32')
        df[df.columns[27:31]] = df[df.columns[27:31]].replace('-', pd.NA).astype('Float32')
        df[df.columns[36:53]] = df[df.columns[36:53]].replace('-', pd.NA).astype('Float32')

        df['geometry'] = gpd.read_file('data/GHS_UCDB_GLOBE_R2024A.gpkg', layer='GHS_UCDB_THEME_GEOGRAPHY_GLOBE_R2024A')['geometry']
        gdf = gpd.GeoDataFrame(df, geometry='geometry')

        gdf.to_file('data/extracted_data.gpkg', layer='cities')
        

    else:
        print('Data already prepared.')


if __name__ == '__main__':
    download_full_dataset()
    prepare_dataframe()