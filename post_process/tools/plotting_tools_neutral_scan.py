
import matplotlib.pyplot as plt
import numpy as np

import tools.plotting_tools_common as tools


def plot_quantity_wrt_TN(ax, quantity, T_N_arr, v_arr,
                         xlabel, ylabel,
                         log_scale=False,
                         linthresh=1e-6,
                         cmap="viridis",
                         norm=None):
    if norm == None:
        norm = plt.Normalize(vmin=np.min(T_N_arr), vmax=np.max(T_N_arr))
    colors = plt.get_cmap(cmap)(norm(T_N_arr))

    idx = np.argsort(T_N_arr)
    quantity = np.asarray(quantity)
    quantity_sorted = quantity[idx]
    colors_sorted = colors[idx]

    for term, color in zip(quantity_sorted, colors_sorted):
        ax.plot(v_arr, term, lw=2, color=color)

    if log_scale:
        ax.set_yscale("symlog", linthresh=linthresh, linscale=0.01)

    ax.axhline(0, color="black", lw=0.8, ls="--")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.25)


def plot_elec_ion_source_terms(source_terms_e_0, source_terms_e_th,
                               source_terms_i_0, source_terms_i_th,
                               T_N_arr, v_arr):
    tools._set_plot_style()
    fig, axes = plt.subplots(2, 2, figsize=(13, 9),
                             sharex=True, constrained_layout=True)
    T_N_arr = np.asarray(T_N_arr)
    norm = plt.Normalize(T_N_arr.min(), T_N_arr.max())
    datasets = [(source_terms_e_0, r"$S_e(v_\perp=0)$"),
                (source_terms_e_th, r"$S_e(v_\perp=v_{T_0})$"),
                (source_terms_i_0, r"$S_i(v_\perp=0)$"),
                (source_terms_i_th, r"$S_i(v_\perp=v_{T_0})$")]

    for ax, (source_terms, ylabel) in zip(axes.flat, datasets):
        plot_quantity_wrt_TN(ax, source_terms, T_N_arr, v_arr,
                             xlabel=r"$v_\parallel$",
                             ylabel=ylabel, log_scale=False,
                             cmap="viridis", norm=norm)
    sm = plt.cm.ScalarMappable(norm=norm, cmap="viridis")
    fig.colorbar(sm, ax=axes, label=r"$T_N$")
    return fig, axes


def plot_GN_at_v(G_N_sc, G_N_ej, i_pll, i_perp, T_N_arr, u_arr, cmap="viridis",
                 title=None):

    fig, axs = plt.subplots(1, 2, figsize=(14, 5), constrained_layout=True)
    norm = plt.Normalize(min(T_N_arr), max(T_N_arr))

    plot_quantity_wrt_TN(axs[0], G_N_sc[:, i_pll, i_perp, :],
                         T_N_arr, u_arr,
                         xlabel=r"$i_u$", ylabel=r"$G_{N,\mathrm{sc}}$")
    plot_quantity_wrt_TN(axs[1], G_N_ej[:, i_pll, i_perp, :],
                         T_N_arr, u_arr,
                         xlabel=r"$i_u$", ylabel=r"$G_{N,\mathrm{ej}}$")

    sm = plt.cm.ScalarMappable(norm=norm, cmap="viridis")
    fig.colorbar(sm, ax=axs, label=r"$T_N$")

    fig.suptitle(title)

    return fig, axs
