import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

#Reading the file
df_sharps_2025 = pd.read_csv("sharps-island_2025.csv", parse_dates=["Observation Timestamp"])
df_choptank_2025 = pd.read_csv("lower-choptank_2025.csv", parse_dates=["Observation Timestamp"])
df_chlorapoint_2025 = pd.read_csv("chlora-point_2025.csv",parse_dates=["Observation Timestamp"])

df_sharps_2024 = pd.read_csv("sharps-island_2024.csv",parse_dates=["Observation Timestamp"])
df_choptank_2024 = pd.read_csv("lower-choptank_2024.csv",parse_dates=["Observation Timestamp"])
df_chlorapoint_2024 = pd.read_csv("chlora-point_2024.csv",parse_dates=["Observation Timestamp"])

#Setting the file to only read the specific sections needed
df_sharps_2025 = df_sharps_2025[
    (df_sharps_2025["depth (m)"] == 15) &
    (df_sharps_2025["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

df_choptank_2025 = df_choptank_2025[
    (df_choptank_2025["depth (m)"] == 8) &
    (df_choptank_2025["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

df_chlorapoint_2025 = df_chlorapoint_2025[
    (df_chlorapoint_2025["depth (m)"] == 8) &
    (df_chlorapoint_2025["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

df_sharps_2024 = df_sharps_2024[
    (df_sharps_2024["depth (m)"] == 15) &
    (df_sharps_2024["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

df_choptank_2024 = df_choptank_2024[
    (df_choptank_2024["depth (m)"] == 8) &
    (df_choptank_2024["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

df_chlorapoint_2024 = df_chlorapoint_2024[
    (df_chlorapoint_2024["depth (m)"] == 8) &
    (df_chlorapoint_2024["O2 Concentration Salinity Adjusted (mg/l) QC"] == "GOOD Value")
][["Observation Timestamp", "O2 Concentration Salinity Adjusted (mg/l)"]]

#Creating the plot for the graph
fig, axes = plt.subplots(3, 2, figsize=(16, 9))
#Created Space, Graphs were too crowded
plt.subplots_adjust(hspace=0.8,wspace=0.3)
#Where graphs are located on columns and rows
ax1 = axes[0, 0]
ax2 = axes[1, 0]
ax3 = axes[2, 0]
ax4 = axes[0, 1]
ax5 = axes[1, 1]
ax6 = axes[2, 1]

def draw_graph(ax, df, title, year, depth):
    #Samples data so that mathlib can leave gaps where no data
    df = df.set_index("Observation Timestamp")
    df = df.resample("10min").mean()
    df = df.reset_index()
    #Axis & Plot Creation
    ax.plot(df["Observation Timestamp"], df["O2 Concentration Salinity Adjusted (mg/l)"], linewidth=1, markersize = 2)
    ax.set_xlabel("Observation Timestamp")
    ax.set_ylabel("Dissolved O2 (mg/l)")
    ax.set_title(f"{title}; Depth: {depth}m", fontweight="bold")
    #Formatted the dates in the axis
    ax.set_xlim(pd.Timestamp(f"{year}-01-01"), pd.Timestamp(f"{year}-12-31"))
    ax.set_ylim(0,15)
    #Formats the months in the proper manner
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    #Lines across points
    ax.axhline(y=5, color="black", linestyle="--", linewidth=1, label = "(5 mg/L)")
    ax.axhline(y=10, color="black", linestyle="--", linewidth=1, label = "(10 mg/L)")

#Create the graphs
draw_graph(ax1, df_sharps_2025, "Sharps Island 2025", 2025, 15)
draw_graph(ax2, df_choptank_2025, "Lower Choptank 2025", 2025, 8)
draw_graph(ax3, df_chlorapoint_2025, "Chlora Point 2025", 2025, 8)
draw_graph(ax4, df_sharps_2024, "Sharps Island 2024", 2024, 15)
draw_graph(ax5, df_choptank_2024, " Lower Choptank 2024", 2024, 8)
draw_graph(ax6, df_chlorapoint_2024, "Chlora Point 2024", 2024, 8)

#Titles
fig.text(0.29, 0.95, "2025", ha="center", fontsize="30", fontweight="bold")
fig.text(0.73, 0.95, "2024", ha="center", fontsize="30", fontweight="bold")

#Create Graphs
plt.savefig("2025_charts.svg")
plt.savefig("2025_charts.png")
plt.show()