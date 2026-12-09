import requests
import pandas as pd
import streamlit as st
import plotly.express as px


# Torture, map all the state names to their abbreviations to use map
US_STATES = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
    "District of Columbia": "DC", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI",
    "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
    "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME",
    "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN",
    "Mississippi": "MS", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE",
    "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM",
    "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI",
    "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX",
    "Utah": "UT", "Vermont": "VT", "Virginia": "VA", "Washington": "WA",
    "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"
}
st.set_page_config(page_title="US Measles & Vaccination Dashboard", page_icon="💉", layout="wide")
st.title("💉👩🏾‍⚕️U.S.A Measles Information Dashboard👩🏾‍⚕️💉")
st.header("FastAPI Backend and Streamlit Frontend Integration")
BASE_URL = "http://127.0.0.1:8000"

# Retrieve data from the FastAPI backend
def get_data (endpoint):
    response = requests.get (
        f"{BASE_URL}/{endpoint}",
        timeout = 10
    )

    response.raise_for_status ()

    # Convert JSON response into a Pandas DataFrame
    return pd.DataFrame (response.json ())

# Retrieve the three processed datasets
#error if cannot connect to backend, stop the streamlit app and display error message
try:
    #Retrieve the three processed datasets
    #Map data
    df_SMea = get_data ("data/map")
    #National data
    df_nat = get_data ("data/national")
    #Vaccination data
    df_Svax = get_data ("data/vaccination")

    ####data wrangling, cleaning, and preprocessing
    # maps the state names to their abbreviations
    df_Svax["location"] = df_Svax["location"].map(US_STATES)
    df_SMea["location"] = df_SMea["location"].map(US_STATES)
    #convert the estimated percent vaccinated column to numeric and remove the % sign
    df_Svax["estimated_percent_vaccinated"] = pd.to_numeric (df_Svax["estimated_percent_vaccinated"].astype (str).str.rstrip ("%"), errors = "coerce")
    df_Svax = df_Svax.dropna(subset=["estimated_percent_vaccinated", "location"])
    #if the location is null, drop the row
    df_SMea = df_SMea.dropna(subset=["location"])
    #create a copy of the vaccination data for the trends tab
    df_Svax_all = df_Svax.copy()
    #filter the vaccination data to only include the 2025-26 school year
    df_Svax = df_Svax_all[df_Svax_all["school_year"] == "2025-26"].copy()
    
except requests.exceptions.RequestException as e:
    st.error(f"Error fetching data from the backend: {e}")
    st.stop()

tot_cases, avg_vax, Max_location, Min_location = st.columns(4)
#stats metrics for the top of the dashboard. show total measles cases, average vaccination rate, highest and lowest vaccination rates
with tot_cases:
#totsl historical
    st.metric("Total Measles Cases in the US (~40-year period)", 
              f"{df_nat['cases'].sum():,}")
with avg_vax:
    #display vaccination rate as percentage with 2 decimal places
    st.metric("Average Vaccination Rate in the US (2025-26)", 
              f"{df_Svax['estimated_percent_vaccinated'].mean():.2f}%")
with Max_location:
    #display location with highest vaccination rate and the rate as percentage with 2 decimal places
    max_vax = df_Svax.nlargest(3, "estimated_percent_vaccinated").iloc[0]
    st.metric("Highest Kindergarten Vaccination Rate", 
              f"{max_vax['location']} ({max_vax['estimated_percent_vaccinated']:.2f}%)")
with Min_location:
    #display location with lowest vaccination rate and the rate as percentage with 2 decimal places
    min_vax = df_Svax.nsmallest(3, "estimated_percent_vaccinated").iloc[0]
    st.metric("Lowest Kindergarten Vaccination Rate", 
              f"{min_vax['location']} ({min_vax['estimated_percent_vaccinated']:.2f}%)")

st.divider()

tabs_maps, tabs_year, tabs_trends = st.tabs(["Maps", "By Year", "Trends"])

with tabs_maps:
    #columns for the maps to be side by side
    S_map, S_vax = st.columns(2)
    with S_map:
        #create a choropleth map using plotly
        map_location = px.choropleth(df_SMea, locations="location", locationmode="USA-states", 
                                color="2026", scope="usa", 
                                labels={"location": "location", "2026": "Number of Cases"}, 
                                title="Measles Cases per State (2026)", 
                                color_continuous_scale="rainbow")
        st.plotly_chart(map_location, use_container_width=True)

    with S_vax:
        #create a choropleth map using plotly
        map_vax = px.choropleth(df_Svax, locations="location", locationmode="USA-states", 
                                color="estimated_percent_vaccinated", scope="usa", 
                                labels={"location": "location", "estimated_percent_vaccinated": "Vaccination Rate"}, 
                                title="Kindergarten Vaccination Rates (2025-26 School Year)", 
                                color_continuous_scale="rainbow", color_continuous_midpoint=95)
        st.plotly_chart(map_vax, use_container_width=True)

with tabs_year:
#By year section (filteredm min max, slider. Slider changes bar chart in correspondence)
    st.header("Measles Cases in the US by Year")
    min_y = int(df_nat["year"].min())
    max_y = int(df_nat["year"].max())
    year_range = st.slider("Select Year Range", min_value=min_y, max_value=max_y, 
                        value=(min_y, max_y))

# ex. 2019, 2020     2019>= 2019 & 2020 <= 2020
#filtered_year = df_year[(df_year["year"] >= year_range[0]) & (df_year["year"] <= year_range[1])]

    #between places it between the two values.
    between_year = df_nat[df_nat["year"].between(year_range[0], year_range[1])]

    #All measles cases in the US by year filtered
    st.metric("Total Measles Cases in United States", between_year["cases"].sum())

    #based on the filtered data, we can create a bar chart using plotly
    bar_year = px.bar(between_year, x="year", y="cases", 
                    labels={"year": "Year", "cases": "Number of Cases"}, 
                    title="Measles Cases in the US by Year", 
                    color="cases", color_continuous_scale="rainbow")
    st.plotly_chart(bar_year, use_container_width=True)


#### Last section, scatter plot of measles cases vs vaccination rates by location
with tabs_trends:
    st.header("Kindergarten Vaccination Rate (2010-2026)")
    selected_locations = st.multiselect("Select locations", 
                                        df_Svax_all["location"].unique(), 
                                        default= ["MA", "CA", "TX", "ID", "NY", "FL"])
    #create a line chart using drop down chooses location, and th eline chart shows the vaccination rate over time for the selected locations
    #multiselect allows for multiple locations to be selected, and the line chart will show all selected locations
    #The line chart will show the vaccination rate over time for each selected location
    line_vax = px.line(df_Svax_all[df_Svax_all["location"].isin(selected_locations)].sort_values("school_year"), x="school_year", y="estimated_percent_vaccinated", 
                    color="location", 
                    labels={"school_year": "School Year", "estimated_percent_vaccinated": "Vaccination Rate"}, 
                    title="Vaccination Rate Trends by state")
    line_vax.update_xaxes(type="category")
    line_vax.add_hline(y=95, line_dash="dash", line_color="black", annotation_text="95% Target", annotation_position="bottom right")
    st.plotly_chart(line_vax, use_container_width=True)

    # Merge the measles and vaccination data
    measles_vax_combo = pd.merge(df_SMea, df_Svax, on="location", how="inner")
    st.header("Measles Cases vs Kindergarten Vaccination Rates (2025-26 School Year)")
    #scatter because vax is percentage, cases is count
    df = measles_vax_combo
    scatter_combo = px.scatter(df, 
                            x="estimated_percent_vaccinated", y="2026", color="location", hover_data=["location"], 
                            labels={"estimated_percent_vaccinated": "Vaccination Rate", "2026": "Number of Cases"}, 
                            title="Measles Cases vs Vaccination Rates by state")
    scatter_combo.add_vline(x=95, line_dash="dash", line_color="black", annotation_text="95% Target", annotation_position="top right")
    st.plotly_chart(scatter_combo, use_container_width=True)