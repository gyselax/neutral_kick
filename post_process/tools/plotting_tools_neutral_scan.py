
import matplotlib.pyplot as plt
import numpy as np

import tools.plotting_tools_common as tools


def plot_quantity_wrt_TN(ax, quantity, T_N_arr, v_arr,
                         xlabel, ylabel,
                         scale="lin",
                         linthresh=1e-6,
                         cmap="viridis",
                         norm=None):

    T_N_arr = np.asarray(T_N_arr)
    quantity = np.asarray(quantity)
    v_arr = np.asarray(v_arr)

    if norm is None:
        norm = plt.Normalize(vmin=np.min(T_N_arr), vmax=np.max(T_N_arr))
    colors = plt.get_cmap(cmap)(norm(T_N_arr))
    idx = np.argsort(T_N_arr)
    quantity_sorted = quantity[idx]
    colors_sorted = colors[idx]

    # Handle both cases:
    # 1. v_arr is common to all curves (1D)
    # 2. v_arr depends on T_N (2D)
    if v_arr.ndim == 1:
        v_arr_sorted = [v_arr] * len(T_N_arr)
    else:
        v_arr_sorted = v_arr[idx]

    for term, v, color in zip(quantity_sorted, v_arr_sorted, colors_sorted):
        ax.plot(v, term, lw=2, color=color)

    if scale == "symlog":
        ax.set_yscale("symlog", linthresh=linthresh,
                      linscale=0.01)
    if scale == "log":
        ax.set_yscale("log")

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
                             ylabel=ylabel, scale="lin",
                             cmap="viridis", norm=norm)
    sm = plt.cm.ScalarMappable(norm=norm, cmap="viridis")
    fig.colorbar(sm, ax=axes, label=r"$T_N$")
    return fig, axes


def plot_GN_at_v(G_N_sc, G_N_ej, i_pll, i_perp, T_N_arr, u_arr, cmap="viridis",
                 scale="lin", title=None):
    tools._set_plot_style()

    G_N_sc = np.asarray(G_N_sc)
    G_N_ej = np.asarray(G_N_ej)
    fig, axs = plt.subplots(1, 2, figsize=(14, 5), constrained_layout=True)
    norm = plt.Normalize(min(T_N_arr), max(T_N_arr))

    plot_quantity_wrt_TN(axs[0], G_N_sc[:, i_pll, i_perp, :],
                         T_N_arr, u_arr,
                         xlabel=r"$i_u$", ylabel=r"$G_{N,\mathrm{sc}}$",
                         scale=scale)
    plot_quantity_wrt_TN(axs[1], G_N_ej[:, i_pll, i_perp, :],
                         T_N_arr, u_arr,
                         xlabel=r"$i_u$", ylabel=r"$G_{N,\mathrm{ej}}$",
                         scale=scale)

    sm = plt.cm.ScalarMappable(norm=norm, cmap="viridis")
    fig.colorbar(sm, ax=axs, label=r"$T_N$")

    fig.suptitle(title, fontsize=14)

    return fig, axs


def plot_GN_at_v_real_ugrid(G_N_sc, G_N_ej, u_arr_sc, u_arr_ej,
                            i_pll, i_perp, T_N_arr, cmap="viridis",
                            scale="lin", title=None):
    tools._set_plot_style()

    G_N_sc = np.asarray(G_N_sc)
    G_N_ej = np.asarray(G_N_ej)
    u_arr_sc = np.asarray(u_arr_sc)
    u_arr_ej = np.asarray(u_arr_ej)
    fig, axs = plt.subplots(1, 2, figsize=(14, 5), constrained_layout=True)
    norm = plt.Normalize(min(T_N_arr), max(T_N_arr))

    plot_quantity_wrt_TN(axs[0], G_N_sc[:, i_pll, i_perp, :],
                         T_N_arr, u_arr_sc[:, i_pll, i_perp, :],
                         xlabel=r"$u$", ylabel=r"$G_{N,\mathrm{sc}}$",
                         norm=norm, scale=scale)
    plot_quantity_wrt_TN(axs[1], G_N_ej[:, i_pll, i_perp, :],
                         T_N_arr, u_arr_ej[:, i_pll, i_perp, :],
                         xlabel=r"$u$", ylabel=r"$G_{N,\mathrm{ej}}$",
                         norm=norm, scale=scale)

    sm = plt.cm.ScalarMappable(norm=norm, cmap="viridis")
    fig.colorbar(sm, ax=axs, label=r"$T_N$")

    fig.suptitle(title, fontsize=14)

    return fig, axs
