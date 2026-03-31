from electrolyzer.simulation.cell_models.pem import PEMCell, PEM_electrolyzer_model
from electrolyzer.simulation.cell_models.alkaline import (
    AlkalineCell,
    ael_electrolyzer_model,
)


cells_to_models = {
    "alkaline": AlkalineCell,
    "PEM": PEMCell,
}

cells_to_curves = {
    "alkaline": ael_electrolyzer_model,
    "PEM": PEM_electrolyzer_model,
}
