import PET 

while True: 
    try: 
        selection = int(input("""
Select which filter to apply to the data.
                              
    1. none
    2. Ram-Lak
    3. Shepp-Logan 
    4. Cosine
    5. Hamming
    6. Hann
            
Selection: """))
    except ValueError:
        print("\n Invalid Selection. Try again.") 
     
    else:
        if selection > 0 and selection < 7:
            if selection == 1: 
                PET.pet_rebuild("PET_Data.txt", "none", 60)
                break
            elif selection == 2: 
                PET.pet_rebuild("PET_Data.txt", "ramp", 60)
                break
            elif selection == 3: 
                PET.pet_rebuild("PET_Data.txt", "shepp-logan", 60)
                break
            elif selection == 4: 
                PET.pet_rebuild("PET_Data.txt", "cosine", 60)
                break
            elif selection == 5: 
                PET.pet_rebuild("PET_Data.txt", "hamming", 60)
                break
            elif selection == 6: 
                PET.pet_rebuild("PET_Data.txt", "hann", 60)
                break