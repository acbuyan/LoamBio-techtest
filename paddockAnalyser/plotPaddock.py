import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from flask import render_template
import geopandas as gpd
import pandas as pd


def plot_paddock(filename=None):

    # read in file to plot
    paddocks = gpd.read_file(filename)

    # separate paddocks with projects from those without
    other = paddocks[paddocks["Project__Name"].isnull()]
    project_paddocks = paddocks[~paddocks["Project__Name"].isnull()]

    # get total acreage for each projects, as well as number of paddocks
    project_acre_areas = paddocks.groupby("Project__Name")["area_acres"].sum()
    num_paddocks_per_project = paddocks.groupby("Project__Name").size()

    # format this data to prepare for plot
    paddock_data = pd.concat([project_acre_areas, num_paddocks_per_project], axis=1)
    paddock_data = paddock_data.reset_index()
    paddock_data = paddock_data.rename(
        columns={0: "Number of Paddocks", "area_acres": "Area in Acres"}
    )

    # sort values so users can see how many acres are devoted to each project in
    # order of magnitude
    paddock_data = paddock_data.sort_values(
        "Area in Acres", ascending=False
    ).reset_index(drop=True)

    # create the plot of the paddocks
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))
    project_paddocks.plot(
        ax=ax1,
        column="Project__Name",
        edgecolor="black",
        legend_kwds={"loc": (1, 0.5)},
        cmap="prism",
    )

    # plot other shapes separately
    other.plot(ax=ax1, color="gray", edgecolor="black")
    ax1.tick_params(
        axis="both",
        which="major",
        bottom=False,
        top=False,
        left=False,
        right=False,
        labelbottom=False,
        labeltop=False,
        labelleft=False,
        labelright=False,
    )

    # set the title for the LHS plot
    ax1.set_title("Paddocks", fontsize=20)

    # get matching colours from the paddock plot
    cmap_prism = mpl.colormaps["prism"]

    # make a table color coded to the paddocks plot for ease of association
    ax2.axis("off")
    ax2.table(
        cellText=paddock_data[["Area in Acres", "Number of Paddocks"]].values,
        colLabels=["Area in Acres", "Number of Paddocks"],
        rowLabels=list(paddock_data["Project__Name"]),
        loc="center",
        rowColours=cmap_prism(np.linspace(0, 1, 5))[::-1],
    )

    # save the figure
    fig.savefig("paddockAnalyser/static/images/plot.png")

    # return the plot in the browser
    return render_template("paddockAnalyser.html")
