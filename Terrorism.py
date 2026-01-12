import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import time

# Streamlit run Terrorism.py


#Link to dataset: https://www.kaggle.com/datasets/START-UMD/gtd
attacks_df_original = pd.read_csv("/Users/markfujii/Desktop/,/DS/globalterrorismdb_0718dist.csv", encoding = 'ISO-8859-1')

#images

#https://storage.googleapis.com/kaggle-datasets-images/504/1012/b4f1185ba3ab02238e27a7e943fc8437/dataset-cover.png
#https://www.cnn.com/interactive/2021/09/us/9-11-photos-cnnphotos/media/images/s_A0AE79177AE22FEDB3174BE4CB5E6C1B34787C78A411A18BEEE28632C821036C_1631293105745_01b.jpg
#https://www.shutterstock.com/image-photo/subang-jaya-malaysia-july-252019-600nw-1469942675.jpg
#https://cdn-icons-png.freepik.com/512/10179/10179167.png
#https://static01.nyt.com/images/2016/02/09/world/09India-web/09India-web-articleLarge.jpg?quality=75&auto=webp&disable=upscale
#https://www.tandfonline.com/cms/asset/c40b27a9-88ab-44e3-ac16-e91aef152217/tarm_a_2277534_uf0001_c.jpg
#https://platform.vox.com/wp-content/uploads/sites/2/chorus/uploads/chorus_asset/file/4047980/shutterstock_20814040.0.jpg?quality=90&strip=all&crop=0%2C8.0282594733462%2C100%2C83.943481053308&w=2400
#https://vid.alarabiya.net/images/2015/12/25/66a5561d-9743-45e9-9c8e-52ec3892ae78/66a5561d-9743-45e9-9c8e-52ec3892ae78_16x9_1200x676.JPG?width=555&format=jpg
#https://www.hollywoodreporter.com/wp-content/uploads/2012/05/fbi_anti_piracy_split_a_l.jpg

#🚨All of the datafram stuff is copy pasted from my last major🚨

#list with the columns I picked out 
columns = ["iyear", "imonth", "iday", "country_txt", "region_txt", "provstate", "city", "location", "summary", "success", "suicide", 
           "attacktype1_txt", "targtype1_txt", "target1", "natlty1_txt", "gname", "motive", "weaptype1_txt", "nkill"]

#Creating a new dataframe by taking only the columns from the list 
#copy() method makes an explicit copy of the original dataframe. I was getting settingwithcopywarning when sorting the attacks_df since it was created from the attacks_df_original so this copy method removes that warning.
attacks_df = attacks_df_original[columns].copy()
#I wanted to have the data go from most modern to oldest so this sorts the year, month, and day in descending order to see most modern first.
#The inplace parameter modifies the original dataframe to apply the sort and the ignore_index parameter replaces the old indexes starting at 0
attacks_df.sort_values(["iyear", "imonth", "iday"], ascending = False, inplace = True, ignore_index = True)


#Sub data table displaying region and attack data

#nkill column data isnt the int type so have to use pandas to_numeric to convert it to int. errors = "coerce" will replace any not convertible data with NaN
attacks_df["nkill"] = pd.to_numeric(attacks_df["nkill"], errors = "coerce")

#Grouping by region and applying mean and count through the agg function on the nkill column
region_df = attacks_df.groupby("region_txt", as_index = False).agg({"nkill" : ["mean", "count"]})

#Same thing as region but grouping by year
year_df = attacks_df.groupby("iyear", as_index = False).agg({"nkill" : ["mean", "count"]})

#Visualizations:

#Pie chart using df grouped by region
pie_chart = plt.pie(region_df.iloc[:, 1], labels = region_df["region_txt"], shadow = True, autopct = "%1.1f%%")
# plt.title("Percentage of Attacks by Region(Pie Chart)")

#grouping number of attacks(which is just number of data points for each year) by year to be able to plot
attacks_by_year = attacks_df.groupby("iyear")["country_txt"].agg("count")

deaths_by_year = attacks_df.groupby("iyear")["nkill"].agg("sum")

#dont need cuz i cant figure out matplotlib figures with streamlit. Just using streamlits chart functions with the dataframes.
# # plt.plot(x = attacks_df["iyear"], y = attacks_df[])
# # by_year.plot(kind = "line", color = "black")
# deaths_by_year.plot(kind = "line", color = "crimson")
# plt.title("Number of Attacks per Year and Number of Deaths from attacks per Year")
# plt.xlabel("year")
# plt.ylabel("Number of Attacks/Deaths")
# plt.legend(["Attacks", "Deaths"])

#First, I have to make 3 different dfs for each region, with just the rows for that region, then group them by the weapon type and how many instances of that weapon type there are

#This africa_weapons variable is first holding the rows where the region is sub-saharan Africa, then is holding the unique cases of weapon type which is then the categories for the bar chart x axis
#did the same for each region
africa_weapons = attacks_df[attacks_df.loc[:, "region_txt"] == "Sub-Saharan Africa"]
africa_weapons = africa_weapons["weaptype1_txt"].unique()
africa_weapons.flags.writeable = False
africa_df = attacks_df[attacks_df.loc[:, "region_txt"] == "Sub-Saharan Africa"].groupby("weaptype1_txt", as_index = False).agg({"weaptype1_txt" : "count"})



central_america_weapons = attacks_df[attacks_df.loc[:, "region_txt"] == "Central America & Caribbean"]
central_america_weapons = central_america_weapons["weaptype1_txt"].unique()
central_america_df = attacks_df[attacks_df.loc[:, "region_txt"] == "Central America & Caribbean"].groupby("weaptype1_txt", as_index = False).agg({"weaptype1_txt" : "count"})


middle_east_weapons = attacks_df[attacks_df.loc[:, "region_txt"] == "Middle East & North Africa"]
middle_east_weapons = middle_east_weapons["weaptype1_txt"].unique()
middle_east_df = attacks_df[attacks_df.loc[:, "region_txt"] == "Middle East & North Africa"].groupby("weaptype1_txt", as_index = False).agg({"weaptype1_txt" : "count"})



#function to call on callback with the corresponding page button - displays all the stuff for this page
def show_overview():
    #displaying text
    st.title(":rainbow[Exploring Terrorism Data] 📊👮🏻‍♂️🌎💣")
    st.balloons()
    st.image("/Users/markfujii/Desktop/,/DS/DS_Images/dataset-cover.png")
    st.write("This project analyzes a comprehensive terrorism dataset containing 181,000 incidents of terrorism across the globe. Through data cleaning, feature engineering, and visualization, it explores patterns in global terrorist activities, including weapon types, geographic distributions, and trends over time. The analysis and visualizations reveal key patterns and insights in the data. This end-to-end project demonstrates the complete data science pipeline from raw data exploration to deployed insights.")
    st.header("Dataset")
    st.image("/Users/markfujii/Desktop/,/DS/DS_Images/dataset-image.png")
    st.write("Original unclean dataset:")
    # head_button = st.button("Click to show first 5 rows", on_click = show_overview)
    # if head_button:
    #     st.dataframe(attacks_df_original.head())
    st.dataframe(attacks_df_original.head())
    st.write("* Dataset is large, 181k rows and 135 columns")
    st.write("* I looked through the preview on Kaggle to determine which columns to use")
    st.image("/Users/markfujii/Desktop/,/;/s_A0AE79177AE22FEDB3174BE4CB5E6C1B34787C78A411A18BEEE28632C821036C_1631293105745_01b.jpg")

    
#function to call on callback with the corresponding page button - displays all the stuff for this page
def show_questions():
    st.title("**Hypothesis / Questions:**")
    #container for a border
    questions_container = st.container(border = True)
    questions_container.write("1. When(year) and where(location) has the most attacks occured?")
    questions_container.write("2. What are the most common attack weapons and targets for each country/region? Is there a reason for these weapons being used/people being targeted?")
    questions_container.write("3. Is there a connection between success of attacks and factors like attack location, attacked nationality, weapon type, or suicide? ")
    st.image("/Users/markfujii/Desktop/,/;/subang-jaya-malaysia-july-252019-600nw-1469942675.webp")


#function to call on callback with the corresponding page button - displays all the stuff for this page
def show_cleaning():
    st.title("Data preparation and Cleaning")
    st.write("Dataset has 135 columns of data, so its been narrowed down to these:")
    columns_container = st.container(border = True)
    columns_container.write("""
                            * iyear(year in which the incident occurred) 
                            * imonth(month in which the incident occurred)
                            * iday(day of the month on which the incident occurred)
                            * country_txt(country or location where the incident occurred)
                            * region_txt(region in which the incident occurred)
                            * provstate(Name (at the time of event) of the 1st order subnational administrative region)
                            * city
                            * location
                            * summary
                            * success(Success of a terrorist strike)
                            * suicide(1 = Yes The incident was a suicide attack. 0 = No There is no indication that the incident was a suicide)
                            * attacktype1_txt(The general method of attack and broad class of tactics used.)
                            * targtype1_txt(The general type of target/victim)
                            * target1(The specific person, building, installation that was targeted and/or victimized)
                            * natlty1_txt(The nationality of the target that was attacked)
                            * gname(The name of the group that carried out the attack)
                            * motive
                            * weaptype1_txt(General type of weapon used in the incident)
                            * nkill(The number of total confirmed fatalities for the incident)
                            """)
    #button to start progress bar
    start_clean_button = st.button("Clean Data 🧼", on_click = show_cleaning)
    if start_clean_button:
        #progress bar
        cleaning_progress = st.progress(0)
        #increasing progress
        for percent in range(101):
            time.sleep(0.01) 
            cleaning_progress.progress(percent, "Cleaning...")
        time.sleep(1)
        #clear the progress bar
        cleaning_progress.empty()
        st.write("Cleaned Dataset:")
        st.dataframe(attacks_df.head())
    st.image("/Users/markfujii/Desktop/,/;/10179167.png")


#this function does the same thing as show_year but displays the "create another new dataframe" button wwhile keeping the first dataframe on the page
def show_year_feature():
    st.title("Feature Engineering")
    st.write("**New sub-dataframes help reveal new insights in the data**") 
    #button starts progress bar
    #two different ones, region and year, for the corresponding dataframes 
    region_button = st.button("Create New Dataframe 🚧🔨⚙️")
    st.write("Number of fatalities(nkill) in Attacks Per Region:")
    st.dataframe(region_df.head())
    year_button = st.button("Create Another New Dataframe 🚧🔨⚙️", on_click = show_features)
    if year_button:
        creating_progress = st.progress(0)
        for percent in range(101):
            time.sleep(0.01)
            creating_progress.progress(percent, "Crafting 🔨")
        time.sleep(1)
        creating_progress.empty()
        st.write("Number of fatalities(nkill) in Attacks Per Year:")
        st.dataframe(year_df.head())
    st.image("/Users/markfujii/Desktop/,/;/09India-web-articleLarge.webp")


#function to call on callback with the corresponding page button - displays all the stuff for this page 
def show_features():
    st.title("Feature Engineering")
    st.write("**New sub-dataframes help reveal new insights in the data**")
    #displays only the first create button but once its pressed and the dataframe is displayed, on callback it will run the other function which will display the second button
    region_button = st.button("Create New Dataframe 🚧🔨⚙️", on_click = show_features)
    if region_button:
        creating_progress = st.progress(0)
        for percent in range(101):
            time.sleep(0.01)
            creating_progress.progress(percent, "Crafting 🔨")
        time.sleep(1)
        creating_progress.empty()
        st.write("Number of fatalities(nkill) in Attacks Per Region:")
        st.dataframe(region_df.head())
        year_button = st.button("Create Another New Dataframe 🚧🔨⚙️", on_click = show_year_feature)
    st.image("/Users/markfujii/Desktop/,/;/09India-web-articleLarge.webp")


#function to call on callback with the corresponding page button - displays all the stuff for this page
def show_graphs():
    st.title("Visualizations")
    text_button_container = st.container(horizontal = True)
    text_button_container.write("View Year(1977 - 2017)")
    #attempted a checkbox that would set the start and end dates to 1977 and 2017, effectively resetting the view frame to all data points. Didnt work though.
    # check_all = text_button_container.checkbox("All Years", on_change = show_graphs)
    # if check_all == True:
    #     start_input = 1977
    #     end_input = 2017

    #first number input slider for the starting year view
    start_input = st.number_input("From", 1977, 2017, value = 1977, on_change = show_graphs)
    #second number input slider for the ending year view
    end_input = st.number_input("To", 1977, 2017, value = 2017, on_change = show_graphs)
    #selectbox to view one of either two graphs
    select_graph_box = st.selectbox("Choose Graph:", ["Number of Attacks per Year", "Number of Deaths from Attacks per Year"], placeholder = "Choose Graph", index = None, on_change = show_graphs)
    if select_graph_box == "Number of Attacks per Year":
        # show_graphs()
        st.write(":blue[Number of Attacks per Year]")
        st.line_chart(deaths_by_year.loc[str(start_input) : str(end_input)], x_label = "year", y_label = "Number of Attacks", color = "#2B4BEB")
    elif select_graph_box == "Number of Deaths from Attacks per Year":
        # show_graphs()
        st.write(":red[Number of Deaths from Attacks per Year]")
        st.line_chart(attacks_by_year.loc[str(start_input) : str(end_input)], x_label = "year", y_label = "Number of Deaths", color = "#F63636")
    
    spacer = st.container(height = 300, border = False)
   
   #these are the bar charts for the other regions with corresponding images
    new_africa_df = pd.DataFrame({"weapon type" : africa_weapons, "uses" : africa_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :orange[sub-Saharan Africa] Region")
    st.bar_chart(new_africa_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#CA6E28")
    st.image("/Users/markfujii/Desktop/,/;/tarm_a_2277534_uf0001_c.jpg")

    new_central_america_df = pd.DataFrame({"weapon type" : central_america_weapons, "uses" : central_america_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :green[Central America & Caribbean] Region")
    st.bar_chart(new_central_america_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#55942B")
    st.image("/Users/markfujii/Desktop/,/;/shutterstock_20814040.0.webp")

    new_middle_east_df = pd.DataFrame({"weapon type" : middle_east_weapons, "uses" : middle_east_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :yellow[Middle East & North Africa]  Region")
    st.bar_chart(new_middle_east_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#CBB736")
    st.image("/Users/markfujii/Desktop/,/;/66a5561d-9743-45e9-9c8e-52ec3892ae78_16x9_1200x676.webp")


#function to call on callback with the corresponding page button - displays all the stuff for this page
def show_conclusions():
    st.title(":rainbow[Conclusions] 🧠")
    st.balloons()
    st.write(":blue[Number of Attacks per Year]")
    #redisplaying the line charts
    st.line_chart(deaths_by_year, x_label = "year", y_label = "Number of Attacks", color = "#2B4BEB")
    st.write(":red[Number of Deaths from Attacks per Year]")
    st.line_chart(attacks_by_year, x_label = "year", y_label = "Number of Deaths", color = "#F63636")
    
    st.write("""
            💡 Insight:
            Terrorism was decreasing since the 1990s but started increasing again since the 2000s. However, since the mid 2010s terrorism has started decreasing. Efforts to decrease terroism are still needed though...
            """)
    
    #redisplaying the bar chartz
    new_africa_df = pd.DataFrame({"weapon type" : africa_weapons, "uses" : africa_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :orange[sub-Saharan Africa] Region")
    st.bar_chart(new_africa_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#CA6E28")
    st.image("/Users/markfujii/Desktop/,/;/tarm_a_2277534_uf0001_c.jpg")
    st.write("""
            💡 Insight:

            In the region with the most attacks, Sub-Saharan Africa, Incendiaries were the most common weapon used in terrorist attacks

            Claim: Terrorist in Africa are most likely operating with less money(they are poor) because the most common weapon used is incendiaries, which are easily homemade.
             """)
    
    new_central_america_df = pd.DataFrame({"weapon type" : central_america_weapons, "uses" : central_america_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :green[Central America & Caribbean] Region")
    st.bar_chart(new_central_america_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#55942B")
    st.image("/Users/markfujii/Desktop/,/;/shutterstock_20814040.0.webp")

    new_middle_east_df = pd.DataFrame({"weapon type" : middle_east_weapons, "uses" : middle_east_df.iloc[: , 0]})
    st.write("Number of Uses of each Weapon Type in :yellow[Middle East & North Africa]  Region")
    st.bar_chart(new_middle_east_df, x = "weapon type", y = "uses", y_label = "Weapon Type", x_label = "Number of Uses", horizontal = True, color = "#CBB736")
    st.image("/Users/markfujii/Desktop/,/;/66a5561d-9743-45e9-9c8e-52ec3892ae78_16x9_1200x676.webp")

    st.write("""
            💡 Insight:
In the Middle East & North Africa Region, firearms were the most commonly used weapons

Claim Gun regulation is most likely limited in countries in this region, and subsequent gun violence is likely high, because firearms have been the most commonly used weapons in terrorist attacks, which means its likely relatively easy for people to get their hands on guns
             """)


    st.space(size = "medium")
    #the container with the columns creates 3 columns and puts the text in the center column so that its centered in the page(very convoluted but i couldnt figure it out just in st.container())
    with st.container(border = False):
        col1, col2, col3 = st.columns([0.5, 4, 0.5]) 
        with col2:
            st.title("☺️💣🌎:rainbow[THANK YOU]🌎💣☺️")
    st.video("/Users/markfujii/Desktop/,/;/Counter-Terrorists win.mp4")

    st.space("medium")
    #same centering process for this part of the text too
    with st.container(border = False):
        col1, col2, col3 = st.columns([1, 2, 1]) 
        with col2:
            st.header("🚨Disclaimer🚨")
    with st.container(border = True, height = 300):
        col1, col2, col3 = st.columns([0.5, 4, 0.5]) 
        with col2:
            st.write("""
                    I in no way intend to make light of the deaths and violence that occur from terrorism and terrorist attacks. I only mean to share my data analysis in a satirical and fun way for the education and greater benefit of all human beings. Terrorism is bad. Here’s a large language models generated disclaimer message that I copy pasted to have a bunch of words on screen. Read at your discretion. Please be advised that the information, content, materials, and various other resources that are being provided to you through this particular communication channel should be considered, understood, and interpreted as being offered strictly and exclusively for general informational purposes only. It is absolutely crucial and fundamentally important that you understand, acknowledge, and fully comprehend that nothing contained herein should be construed, interpreted, or understood as constituting professional advice of any kind whatsoever, including but not limited to legal advice, medical advice, financial advice, tax advice, investment advice, or any other form of specialized professional guidance or consultation. Furthermore, it is essential to note and understand that while reasonable efforts have been made to ensure the accuracy and reliability of the information presented, we cannot and do not guarantee, warrant, or represent in any way, shape, or form that the information provided is completely accurate, up-to-date, comprehensive, or suitable for your particular individual circumstances, needs, or requirements. The information may contain errors, omissions, inaccuracies, or outdated content, and therefore should not be relied upon as the sole basis for making any important decisions or taking any significant actions. By accessing, reading, or utilizing this information in any manner whatsoever, you hereby acknowledge, agree, and accept that you are doing so entirely at your own risk and discretion. You further acknowledge that we shall not be held liable, responsible, or accountable for any damages, losses, injuries, or consequences of any nature whatsoever that may arise from your use of or reliance upon this information. Please consult with appropriate qualified professionals before making any decisions.

                     """)
    st.image("/Users/markfujii/Desktop/,/;/fbi_anti_piracy_split_a_l.webp")
        



#displays buttons and texts on sidebar
with st.sidebar:
    st.write(":rainbow[**Project Pages**]")
    st.write("-------⬇-------")
    overview_button = st.button("Overview", help = "Project Overview", type = "primary")
    st.write("-------⬇-------")
    questions_button = st.button("Hypothesis & Questions", help = "Guiding Questions", type = "primary")
    st.write("-------⬇-------")
    cleaning_button = st.button("Data Cleaning", help = "Cleaning the Data", type = "primary")
    st.write("-------⬇-------")
    features_button = st.button("Feature Engineering", help = "Creating New Dataframes", type = "primary")
    st.write("-------⬇-------")
    graphs_button = st.button("Visualizations", help = "GRAPHS!!!", type = "primary")
    st.write("-------⬇-------")
    conclusions_button = st.button("Conclusions", help = "Final Analysis", type = "primary")
    st.write("-------🏁-------")

#if statements for when buttons are pressed(the session state thing doesnt actually do anything but its just for reference if i need to know what page its on for any code)
if overview_button:
    st.session_state["page"] = "overview"
    on_click = show_overview()
if questions_button:
    st.session_state["page"] = "questions"
    on_click = show_questions()
if cleaning_button:
    st.session_state["page"] = "columns"
    on_click = show_cleaning()
if features_button:
    st.session_state["page"] = "features"
    on_click = show_features()
if graphs_button:
    st.session_state["page"] = "graphs"
    on_click = show_graphs()
if conclusions_button:
    st.session_state["page"] = "conclusions"
    on_click = show_conclusions()


