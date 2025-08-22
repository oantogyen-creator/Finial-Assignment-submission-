# base class
class Formula:
    def calculate(self):
        pass


# 1. Porosity
class Porosity(Formula):
    def calculate(self):
        try:
            pore_volume = float(input("enter pore volume: "))
            bulk_volume = float(input("enter bulk volume: "))
            p = pore_volume / bulk_volume
            return f"porosity ={p}"
        except ZeroDivisionError:
            return "Error : bulk_volumemust not be zero"
        except ValueError:
            return "Error : enter only numbers"


# 2. Formation Volume Factor
class FormationvolumeFactor(Formula):
    def calculate(self):
        try:
            vb = float(input("enter reservoir volume of oil at reservoir condintion: "))
            vo = float(input("enter standard volume of oil at reservoir surface: "))
            Bo = vb / vo
            return f"FormationvolumeFactor = {Bo}"
        except ZeroDivisionError:
            return"Error : vo must not be zero"
        except ValueError:
            return"Error : entry only numbers"


# 3. API Gravity
class APIGravity(Formula):
    def calculate(self):
        try:
            rho_oil= float(input("enter density of oil: "))
            rho_water = float(input("enter density of water: "))
            SG = rho_oil / rho_water
            API = (141.5 / SG) - 131.5
            return f"APIGravity = {API}"
        except ZeroDivisionError:
            return "Error : SG must not be zero"
        except ValueError:
            return "Error : enter only numbers"


# 4. Gas Density
class GasDensity(Formula):
    def calculate(self):
        try:
            M = float(input("enter fluid molar mass: "))
            P = float(input("enter gas pressure: "))
            T = float(input("enter temperature"))
            R= 8.314
            rho = (P*M) / (R*T)
            return f"GasDensity = {rho}"
        except ZeroDivisionError:
            return "Error : temperature must not be zero"
        except ValueError:
            return "Error : enter only numbers"



# 5. Darcy's Law
class DarcyLaw(Formula):
    def calculate(self):
        try:
            k = float(input("enter permeability (k): "))
            A = float(input("enter cross-sectional area (A): "))
            dp = float(input("enter pressure difference (ΔP): "))
            mu = float(input("enter viscosity (μ): "))
            L = float(input("enter length (L): "))
            q = (k * A * dp) / (mu * L)
            return f"DarcyLaw = {q}"
        except ZeroDivisionError:
            return "Error : viscosity and length must be zero"
        except ValueError:
            return "Error : enter numbers"
        
# 6. Hydrostatic Pressure
class HydrostaticPressure(Formula):
    def calculate(self):
        try:
            rho = float(input("enter fluid density (ρ): "))
            g = 9.81
            h = float(input("enter depth (h): "))
            HP = rho * g * h
            return f"HydrostaticPressur ={HP} "
        except ValueError:
            return "Error : enter nubers"
        else:
            print("hydrostatic pressure is:", pressure)


# polymorphism
def run_formula(formula: Formula):
    formula.calculate()


# main
if __name__ == "__main__":
    formulas = [
        Porosity(),
        FormationvolumeFactor(),
        APIGravity(),
        GasDensity(),
        DarcyLaw(),
        HydrostaticPressure()
    ]
while True:
    print("select a formula to calculate:")
    for i, f in enumerate(formulas, 1):
        print(i, f.__class__.__name__)

    try:
        choice = int(input("enter choice (1-6): "))
        if choice ==0:
            print("Exiting program...")
            break
        elif 1 <= choice <= len(Formula):
            result = Formula[choice - 1]
            [1].calculate()
            print(result)
        else:
            print("invalid choice")
    except ValueError:
        print("error : enter only numbers")
    