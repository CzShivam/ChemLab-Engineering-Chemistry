ELEMENTS = {
1:("H","Hydrogen","1s1",1,"s",1),2:("He","Helium","1s2",1,"s",2),
3:("Li","Lithium","1s2 2s1",2,"s",1),4:("Be","Beryllium","1s2 2s2",2,"s",2),
5:("B","Boron","1s2 2s2 2p1",2,"p",3),6:("C","Carbon","1s2 2s2 2p2",2,"p",4),
7:("N","Nitrogen","1s2 2s2 2p3",2,"p",5),8:("O","Oxygen","1s2 2s2 2p4",2,"p",6),
9:("F","Fluorine","1s2 2s2 2p5",2,"p",7),10:("Ne","Neon","1s2 2s2 2p6",2,"p",8),
11:("Na","Sodium","1s2 2s2 2p6 3s1",3,"s",1),12:("Mg","Magnesium","1s2 2s2 2p6 3s2",3,"s",2),
13:("Al","Aluminium","1s2 2s2 2p6 3s2 3p1",3,"p",3),14:("Si","Silicon","1s2 2s2 2p6 3s2 3p2",3,"p",4),
15:("P","Phosphorus","1s2 2s2 2p6 3s2 3p3",3,"p",5),16:("S","Sulfur","1s2 2s2 2p6 3s2 3p4",3,"p",6),
17:("Cl","Chlorine","1s2 2s2 2p6 3s2 3p5",3,"p",7),18:("Ar","Argon","1s2 2s2 2p6 3s2 3p6",3,"p",8),
19:("K","Potassium","1s2 2s2 2p6 3s2 3p6 4s1",4,"s",1),20:("Ca","Calcium","1s2 2s2 2p6 3s2 3p6 4s2",4,"s",2)
}
def element_data(z):
    if z not in ELEMENTS: raise ValueError("Atomic number must be from 1 to 20.")
    return ELEMENTS[z]

if __name__ == "__main__":
    try:
        z=int(input("Atomic number (1-20): "))
        symbol,name,config,period,block,valence=element_data(z)
        print(f"{name} ({symbol})\nConfiguration: {config}\nPeriod: {period}\nBlock: {block}\nValence electrons: {valence}\nClass: Representative element")
    except ValueError as exc: print("Input error:",exc)
