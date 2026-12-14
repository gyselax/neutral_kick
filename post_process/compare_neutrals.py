#!/usr/bin/env python3

from pathlib import Path
import matplotlib.pyplot as plt
import argparse
import os
import numpy as np

import tools.plotting_tools_iz as plot_iz
import tools.plotting_tools_neutrals as plot_neutrals
import tools.plotting_tools_common as plot
import tools.loading_tools_neutrals as load
import tools.term as term

if __name__ == '__main__':

    if not os.path.exists("pdf_plots"):
        os.makedirs("pdf_plots")

    parser = argparse.ArgumentParser(
        description="Compare neutrals simulation results")
    parser.add_argument("locations", nargs="+",
                        help="Directories containing simulation results")
    parser.add_argument("--show", action="store_true", help="Display figures")
    args = parser.parse_args()
    locations = [Path(loc) for loc in args.locations]

    SHOW_FIG = args.show

    commons = []
    simulations = []
    for location in locations:
        parent_dir = location.parent
        common = load.get_neutrals_common_data(parent_dir)
        sim = load.get_neutral_loc_data(
            location, common["N_vpll"], common["N_mu"])
        commons.append(common)
        simulations.append(sim)

    source_e_vperp0 = []
    source_e_vperpth = []
    source_i_vperp0 = []
    source_i_vperpth = []
    T_N_arr = []
    for sim, common in zip(simulations, commons):
        v_pll_grid = common["v_pll_grid"]
        mu_grid = common["mu_grid"]
        B = sim["B"]
        T_N = common["T_N"]
        i_perp_0 = np.argmin(mu_grid)
        i_perp_th = np.argmin(np.abs(mu_grid - (1 / (2 * B))))

        source_e_vperp0.append(sim["S_e"][:, i_perp_0])
        source_e_vperpth.append(sim["S_e"][:, i_perp_th])
        source_i_vperp0.append(sim["S_i"][:, i_perp_0])
        source_i_vperpth.append(sim["S_i"][:, i_perp_th])
        T_N_arr.append(T_N)

    plot_neutrals.plot_comparison_source_terms(source_e_vperp0, source_e_vperpth,
                                               source_i_vperp0, source_i_vperpth,
                                               T_N_arr, v_pll_grid)
    plt.savefig("pdf_plots/neutral_scan.pdf")

    if SHOW_FIG:
        plt.show()
