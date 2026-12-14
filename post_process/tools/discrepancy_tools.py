import matplotlib.pyplot as plt
import numpy as np

from math import pi

import tools.plotting_tools_common as tools


def get_discr_w_temp(common, terms_arr):
    v_pll = common["v_pll"]
    v_perp = common["v_perp"]

    temperatures = []
    fluid_ej = []
    kin_ej = []
    fluid_diff = []
    kin_diff = []
    fluid_tails = []
    kin_tails = []
    fluid_total = []
    kin_total = []

    for terms in terms_arr:
        kin = terms["kin"]
        fluid = terms["fluid"]
        temperatures.append(terms["T_e"])

        # disagree zone
        mask_disagree = (kin * fluid < 0)
        kin_masked = np.where(mask_disagree, kin, 0)
        fluid_masked = np.where(mask_disagree, fluid, 0)
        kin_integral = 2 * pi * np.trapz(
            np.trapz(kin_masked * v_perp, v_perp, axis=1), v_pll)
        kin_diff.append(kin_integral)
        fluid_integral = 2 * pi * np.trapz(
            np.trapz(fluid_masked * v_perp, v_perp, axis=1), v_pll)
        fluid_diff.append(fluid_integral)

        # ejection zone
        mask_ej = (kin > 0) & (fluid > 0)
        kin_masked = np.where(mask_ej, kin, 0)
        fluid_masked = np.where(mask_ej, fluid, 0)
        kin_integral = 2 * pi * np.trapz(
            np.trapz(kin_masked * v_perp, v_perp, axis=1), v_pll)
        kin_ej.append(kin_integral)
        fluid_integral = 2 * pi * np.trapz(
            np.trapz(fluid_masked * v_perp, v_perp, axis=1), v_pll)
        fluid_ej.append(fluid_integral)

        # tails
        mask_tails = (kin < 0) & (fluid < 0)
        kin_masked = np.where(mask_tails, kin, 0)
        fluid_masked = np.where(mask_tails, fluid, 0)
        kin_integral = 2 * pi * np.trapz(
            np.trapz(kin_masked * v_perp, v_perp, axis=1), v_pll)
        kin_tails.append(kin_integral)
        fluid_integral = 2 * pi * np.trapz(
            np.trapz(fluid_masked * v_perp, v_perp, axis=1), v_pll)
        fluid_tails.append(fluid_integral)

        # total
        kin_integral = 2 * pi * np.trapz(
            np.trapz(kin * v_perp, v_perp, axis=1), v_pll)
        kin_total.append(kin_integral)
        fluid_integral = 2 * pi * np.trapz(
            np.trapz(fluid * v_perp, v_perp, axis=1), v_pll)
        fluid_total.append(fluid_integral)

    M_PREC = 1e-14
    PREC = 1e-5
    assert (np.max(np.abs(np.array(fluid_ej) + np.array(fluid_diff) +
            np.array(fluid_tails) - np.array(fluid_total))) < M_PREC)
    assert (np.max(np.abs(np.array(kin_ej) + np.array(kin_diff) +
            np.array(kin_tails) - np.array(kin_total))) < M_PREC)
    assert (np.max(np.abs(np.array(kin_total) - np.array(fluid_total))) < PREC)

    out = {"temperatures": temperatures,
           "fluid_ej": fluid_ej,
           "kin_ej": kin_ej,
           "fluid_diff": fluid_diff,
           "kin_diff": kin_diff,
           "fluid_tails": fluid_tails,
           "kin_tails": kin_tails,
           "fluid_total": fluid_total,
           "kin_total": kin_total
           }
    return out


def plot_data_discr_w_temp(to_plot):
    temperatures = to_plot["temperatures"]
    fluid_ej = to_plot["fluid_ej"]
    kin_ej = to_plot["kin_ej"]
    fluid_diff = to_plot["fluid_diff"]
    kin_diff = to_plot["kin_diff"]
    fluid_tails = to_plot["fluid_tails"]
    kin_tails = to_plot["kin_tails"]

    fluid_total = np.array(to_plot["fluid_total"])
    kin_total = np.array(to_plot["kin_total"])

    tools._set_plot_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4), dpi=400)

    quantities = [(fluid_ej, kin_ej, "o", "-", "(1)"),
                  (fluid_diff, kin_diff, "x", "-", "(2)"),
                  (fluid_tails, kin_tails, "", "--", "(3)")]

    for fluid, kin, marker, line, label in quantities:
        style = dict(linestyle=line, linewidth=1.5,
                     marker=marker, markersize=5,
                     markeredgewidth=1.2)
        fluid = np.array(fluid)
        kin = np.array(kin)

        # Left: original quantities
        ax1.plot(temperatures, fluid, color="tab:red",
                 mfc="white", mec="tab:red",
                 label=f"Fluid {label}", **style)
        ax1.plot(temperatures, kin, color="tab:blue",
                 mfc="white", mec="tab:blue",
                 label=f"Kin {label}", **style)

        # Right: normalised quantities
        ax2.plot(temperatures, fluid / fluid_total, color="tab:red",
                 mfc="white", mec="tab:red",
                 label=f"Fluid {label}", **style)
        ax2.plot(temperatures, kin / kin_total, color="tab:blue",
                 mfc="white", mec="tab:blue",
                 label=f"Kin {label}", **style)

    crossing_pt = np.argmin(np.abs(kin_diff) + np.abs(fluid_diff))
    x_cross = temperatures[crossing_pt]
    for ax in (ax1, ax2):
        ax.axhline(0, color="tab:green", linewidth=1)
        ax.axvline(x_cross, color="black", linestyle="dashed", linewidth=1)
        ticks = sorted([*ax.get_xticks(), x_cross])
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{tick:.2f}" if np.isclose(
            tick, x_cross) else f"{tick:g}" for tick in ticks])
        ax.grid(visible=True, which="both", linewidth=0.5)
        ax.set_xlabel(r"$T_e[eV]$")
        ax.tick_params(direction="in", top=True, right=True)

    ax1.legend(frameon=True, loc="upper left")
    ax1.set_ylabel(r"$S^{(r)}_{n,e}\ [n_0\Omega_{c,i}]$")
    ax2.set_ylabel(r"$S^{(r)}_{n,e}/S_{n,e}^\mathrm{iz}\ [/]$")

    fig.tight_layout()
    fig.savefig("pdf_plots/discr.pdf")


def plot_discr_w_temp(to_plot):
    temperatures = to_plot["temperatures"]
    fluid_ej = to_plot["fluid_ej"]
    kin_ej = to_plot["kin_ej"]
    fluid_diff = to_plot["fluid_diff"]
    kin_diff = to_plot["kin_diff"]
    fluid_tails = to_plot["fluid_tails"]
    kin_tails = to_plot["kin_tails"]

    tools._set_plot_style()
    fig, (ax1) = plt.subplots(1, 1, figsize=(6, 4), dpi=400)

    quantities = [(fluid_ej, kin_ej, "o", "-", "(1)"),
                  (fluid_diff, kin_diff, "x", "-", "(2)"),
                  (fluid_tails, kin_tails, "", "--", "(3)")]

    for fluid, kin, marker, line, label in quantities:
        style = dict(linestyle=line, linewidth=1.5,
                     marker=marker, markersize=5,
                     markeredgewidth=1.2)
        fluid = np.array(fluid)
        kin = np.array(kin)

        ax1.plot(temperatures, np.abs(kin - fluid), color="black",
                 mfc="white", mec="black",
                 label=f"Difference {label}", **style)

    crossing_pt = np.argmin(np.abs(kin_diff) + np.abs(fluid_diff))
    x_cross = temperatures[crossing_pt]
    ax1.axhline(0, color="tab:green", linewidth=1)
    ax1.axvline(x_cross, color="black", linestyle="dashed", linewidth=1)
    ticks = sorted([*ax1.get_xticks(), x_cross])
    ax1.set_xticks(ticks)
    ax1.set_xticklabels([f"{tick:.2f}" if np.isclose(
        tick, x_cross) else f"{tick:g}" for tick in ticks])
    ax1.grid(visible=True, which="both", linewidth=0.5)
    ax1.set_xlabel(r"$T_e[eV]$")
    ax1.tick_params(direction="in", top=True, right=True)

    ax1.legend(frameon=True, loc="upper left")
    ax1.set_ylabel(r"$S^{(r)}_{n,e}\ [n_0\Omega_{c,i}]$")

    fig.tight_layout()
    fig.savefig("pdf_plots/discr_diff.pdf")
