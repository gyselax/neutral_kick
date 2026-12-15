#!/usr/bin/env python3

from pathlib import Path
import matplotlib.pyplot as plt
import argparse
import numpy as np

import tools.plotting_tools_neutral_scan as neutral_scan
import tools.loading_tools_neutrals as load

if __name__ == '__main__':

    Path("pdf_plots").mkdir(exist_ok=True)

    parser = argparse.ArgumentParser(
        description="Compare neutrals simulation results")
    parser.add_argument("parent_dir",
                        nargs="?", default=".",
                        help="Directory containing NEUTRALS_* simulations")
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()

    parent_dir = Path(args.parent_dir)

    # Find and sort neutral simulations
    locations = sorted(parent_dir.glob("NEUTRALS_*"),
                       key=lambda p: float(p.name.split("_")[1]))
    if not locations:
        raise FileNotFoundError("No neutral simulations found.")

    # plotting G_N
    T_N_arr = []
    G_N_sc_scan = []
    G_N_ej_scan = []
    u_arr_sc_scan = []
    u_arr_ej_scan = []

    for location in locations:
        common = load.get_neutrals_common_data(location)
        mu_grid = common["mu_grid"]
        v_pll = common["v_pll_grid"]
        G_N_sc = common["G_N_sc"]
        G_N_ej = common["G_N_ej"]

        u_arr = np.arange(G_N_sc.shape[2])

        i_perp_0 = np.argmin(mu_grid)
        i_pll_0 = np.argmin(v_pll)
        i_pll_th = np.argmin(np.abs(v_pll - 1))

        G_N_sc_scan.append(G_N_sc)
        G_N_ej_scan.append(G_N_ej)

        if common["u_arr_sc"] is not None:
            u_arr_sc_scan.append(common["u_arr_sc"])
            u_arr_ej_scan.append(common["u_arr_ej"])

        T_N_arr.append(common["T_N"])

    neutral_scan.plot_GN_at_v(G_N_sc_scan, G_N_ej_scan,
                              i_pll_0, i_perp_0,
                              T_N_arr, u_arr,
                              scale="lin",
                              title=r"$G^N$ at $(v_\parallel, v_\perp)=(0,0)$")

    neutral_scan.plot_GN_at_v(G_N_sc_scan, G_N_ej_scan,
                              i_pll_th, i_perp_0,
                              T_N_arr, u_arr,
                              scale="lin",
                              title=r"$G^N$ at $(v_\parallel, v_\perp)=(v_T,0)$")

    if common["u_arr_sc"] is not None:
        fig, _ = neutral_scan.plot_GN_at_v_real_ugrid(G_N_sc_scan, G_N_ej_scan,
                                                      u_arr_sc_scan, u_arr_ej_scan,
                                                      i_pll_0, i_perp_0,
                                                      T_N_arr,
                                                      scale="lin",
                                                      title=r"$G^N$ at $(v_\parallel, v_\perp)=(0,0)$ on the real u grid")
        fig.savefig("pdf_plots/G_N_00_realgrid.pdf")
        fig, _ = neutral_scan.plot_GN_at_v_real_ugrid(G_N_sc_scan, G_N_ej_scan,
                                                      u_arr_sc_scan, u_arr_ej_scan,
                                                      i_pll_th, i_perp_0,
                                                      T_N_arr,
                                                      scale="lin",
                                                      title=r"$G^N$ at $(v_\parallel, v_\perp)=(v_T,0)$ on the real u grid")
        fig.savefig("pdf_plots/G_N_00_realgrid.pdf")

    # plot source terms at all the spacial locations
    # Find spatial locations
    spatial_locations = sorted(p.name
                               for p in locations[0].glob("phi_*_r_*_theta_*")
                               if p.is_dir())

    for spatial_loc in spatial_locations:
        source_e_vperp0 = []
        source_e_vperpth = []
        source_i_vperp0 = []
        source_i_vperpth = []

        for location in locations:
            common = load.get_neutrals_common_data(location)
            sim = load.get_neutral_loc_data(location / spatial_loc,
                                            common["N_vpll"],
                                            common["N_mu"])
            mu_grid = common["mu_grid"]
            v_pll = common["v_pll_grid"]
            B = sim["B"]

            i_perp_0 = np.argmin(mu_grid)
            i_perp_th = np.argmin(np.abs(mu_grid - 1 / (2 * B)))
            i_pll_0 = np.argmin(v_pll)
            i_pll_th = np.argmin(np.abs(v_pll - 1))

            source_e_vperp0.append(sim["S_e"][:, i_perp_0])
            source_e_vperpth.append(sim["S_e"][:, i_perp_th])
            source_i_vperp0.append(sim["S_i"][:, i_perp_0])
            source_i_vperpth.append(sim["S_i"][:, i_perp_th])

        # Electron and ion source terms
        fig, axs = neutral_scan.plot_elec_ion_source_terms(source_e_vperp0, source_e_vperpth,
                                                           source_i_vperp0, source_i_vperpth,
                                                           T_N_arr, common["v_pll_grid"])
        fig.suptitle(spatial_loc)
        fig.savefig(f"pdf_plots/neutral_scan_{spatial_loc}.pdf")

    if args.show:
        plt.show()
