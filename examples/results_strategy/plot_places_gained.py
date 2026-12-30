"""
Number of places gained and lost during a race
==============================================

This chart shows the number of places gained and lost during a race and
compares each driver's grid position with their finishing position.
"""

import matplotlib.pyplot as plt

import fastf1.plotting
from fastf1.ergast import Ergast


fastf1.plotting.setup_mpl(color_scheme="fastf1")

##############################################################################
# Using the results of the 2024 Italian Grand Prix (round 16).

results = Ergast().get_race_results(season=2024, round=16).content[0]

##############################################################################
# Number of places gained is the grid position minus the finishing position.
# The drivers who did not finish still get a finishing position, so they
# can show a big loss.

results["places_gained"] = results["grid"] - results["position"]
results = results.sort_values("places_gained")

##############################################################################
# The bars are sorted and there will be one bar for each driver.

colors = ["crimson" if v < 0 else "seagreen" for v in results["places_gained"]]

plt.barh(results["driverCode"], results["places_gained"],color=colors)
plt.axvline(0, color="white", linewidth=0.8)
plt.xlabel("Places gained")
plt.title("2024 Italian Grand Prix")
plt.tight_layout()
plt.show()



