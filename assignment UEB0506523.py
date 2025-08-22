class Formulas: 
    def calculate(self):
        pass
    #darcy law
    class darcylaw(Formulas):
        def calculate(self):
            try:
                k = float(input("enter permeability:"))
                A = float(input("enter cross sectional area:"))
                dp = float(input("enter change in pressure:"))
                mu = float(input("enter viscosity:"))
                L = float(input("enter length:"))
                q = (k*A*dp)/(mu*L)
            except ZeroDivisionError:
                print("viscosity and length must not be zero")
            except ValueError:
                print("enter only numbers")
            else:
                print("flow rate is:", q)
# # hydrostatic pressure
# class hydrostaticprssure(Formulas):
#     def calculate(self):
#         try:
            
                
                
    