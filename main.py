

carrier = 74e9      # Hz
bandwidth = 1e9     # Hz
c = 3e8                # m/s

wavelength = c / carrier

resolution =  c / (2* bandwidth)

# optional bandwidth = c/ (2*resolution)    # om man vill mata mm istället



print("våglängd"+str(wavelength*1000)+"mm"+ " upplösning: "+str(resolution)+"M")



 # om du vill skapa en inmatning i terminal eller konsol std::cout << "Mata in bandbredden for att rakna ut upplosningen: " << std::endl;
#
#     std::cin >> B;  fel! det är input() för python


#def calculate_wavelength(carrier):                   eller ta in lista eller array
 #   result = c / carrier
  #  return result

#def calculate_resolution(wavelength):
 #   result = c / (2*wavelength)
  #  return result*1000                              för konvertion till mm


  # GHz = 1e9
# c = 3e8
#
# carrier = float(input("Carrier (GHz): ")) * GHz
# bandwidth = float(input("Bandwidth (GHz): ")) * GHz
#
# wavelength = c / carrier
# resolution = c / (2 * bandwidth)
#
# print(f"\nWavelength: {wavelength*1e3:.3f} mm")
# print(f"Resolution: {resolution*1e3:.3f} mm")