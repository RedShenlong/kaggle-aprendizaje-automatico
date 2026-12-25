"""Estilo común de las gráficas: fondo oscuro, rojo para lo que se cuenta y gris para el contexto."""
import matplotlib.pyplot as plt

ROJO, ORO, GRIS, TINTA, FONDO = "#f5342c", "#ffb23e", "#5b5254", "#f4efec", "#0f0d11"

def aplicar():
    plt.rcParams.update({
        "figure.facecolor": FONDO, "axes.facecolor": FONDO, "savefig.facecolor": FONDO, "figure.dpi": 130,
        "text.color": TINTA, "axes.labelcolor": "#c9c0bb", "xtick.color": "#c9c0bb", "ytick.color": "#c9c0bb",
        "axes.edgecolor": "#3a3336", "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlesize": 13, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 12,
        "grid.color": "#2a2427", "axes.axisbelow": True, "legend.frameon": False, "font.size": 10.5,
    })

def guardar(nombre):
    plt.tight_layout()
    plt.savefig(f"figuras/{nombre}.png", bbox_inches="tight", pad_inches=0.2)
    plt.show()
