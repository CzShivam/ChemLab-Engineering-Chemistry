POLYMERS = {
 "PVC": ("Thermoplastic","Vinyl chloride","Chemical resistance; durable; electrical insulation","Pipes, cable insulation, flooring"),
 "PMMA": ("Thermoplastic","Methyl methacrylate","Transparent; weather resistant; lightweight","Lenses, displays, aircraft windows"),
 "Teflon": ("Thermoplastic","Tetrafluoroethylene","Low friction; chemical and heat resistance","Non-stick coatings, seals, bearings"),
 "Nylon-6": ("Thermoplastic","Caprolactam","Strong; abrasion resistant","Textiles, gears, bearings"),
 "Nylon-6,6": ("Thermoplastic","Hexamethylenediamine + adipic acid","High strength; wear resistance","Tyre cords, engineering parts"),
 "Polyester": ("Thermoplastic (common PET)","Ethylene glycol + terephthalic acid","Strong; transparent; moisture resistant","Fibres, bottles, films"),
 "Phenol-formaldehyde": ("Thermosetting","Phenol + formaldehyde","Hard; heat resistant; electrical insulation","Switches, laminates, handles"),
 "Urea-formaldehyde": ("Thermosetting","Urea + formaldehyde","Hard; rigid; electrical insulation","Plywood adhesive, moulded fittings"),
 "Buna-N": ("Elastomer","1,3-butadiene + acrylonitrile","Oil and fuel resistant","Fuel hoses, seals, gaskets"),
 "Buna-S": ("Elastomer","1,3-butadiene + styrene","Good abrasion resistance","Tyres, footwear, conveyor belts"),
 "PLA": ("Biodegradable thermoplastic","Lactic acid (via lactide)","Biodegradable under suitable industrial composting conditions","Packaging, disposable items")
}

if __name__ == "__main__":
    print("Available:", ", ".join(POLYMERS))
    name = input("Enter polymer name: ").strip()
    item = POLYMERS.get(name)
    if not item: print("Polymer not found.")
    else:
        print("Class:",item[0],"\nMonomer(s):",item[1],"\nProperties:",item[2],"\nApplications:",item[3])
