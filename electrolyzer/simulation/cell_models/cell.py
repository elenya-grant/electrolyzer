# this file will contain a cell base-class
from attrs import field, define
from scipy.constants import physical_constants

from electrolyzer.simulation.base import BaseClass
from electrolyzer.tools.validators import range_val


# Constants #
#############
F, _, _ = physical_constants["Faraday constant"]  # Faraday's constant [C/mol]


@define
class CellBase(BaseClass):

    turndown_ratio: float
    max_current_density: float

    f_1: float  # faradaic coefficient in mA^2/cm^4
    f_2: float = field(validator=range_val(0, 1))  # faradaic coefficient [unitless]

    # num hydrogen molecules transferred per reaction
    z: int = 2  # TODO: rename for H2
    # TODO: add variable for O2

    M_H: float = 1.00784  # molecular weight of Hydrogen [g/mol]
    M_0: float = 15.999  # molecular weight of Oxygen [g/mol]
    M_K: float = 39.0983  # molecular weight of Potassium [g/mol]
    lhv: float = 33.33  # lower heating value of H2 [kWh/kg]
    hhv: float = 39.41  # higher heating value of H2 [kWh/kg]
    gibbs: float = 237.24e3  # Gibbs Energy of global reaction (J/mol)

    def calc_total_resistance(self, T_C, I):
        raise NotImplementedError("This method should be implemented in a subclass.")

    def calc_ohmic_overpotential(self, T_C, I):
        R_tot = self.calc_total_resistance(T_C, I)
        V_ohm = I * R_tot
        return V_ohm

    def calc_reversible_voltage(self):
        return self.gibbs / (self.z * F)

    def calc_Urev(self, T_C, P):
        raise NotImplementedError("This method should be implemented in a subclass.")

    def calc_activation_overpotential(self, T_C, I):
        raise NotImplementedError("This method should be implemented in a subclass.")

    def calc_cell_voltage(self, I, T_C):
        V_rev = self.calc_Urev(T_C, self.pressure_operating)
        V_act_a, V_act_c = self.calc_activation_overpotential(T_C, I)
        V_ohm = self.calc_ohmic_overpotential(T_C, I)
        V_cell = V_rev + V_ohm + V_act_a + V_act_c  # Eqn 4
        return V_cell
