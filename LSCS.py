import os
import shutil
import fnmatch

#This will set the DLC directory for cross compatibillity
DLC_Directory = os.path.join("update", "x64", "dlcpacks")

#The required DLC packs for running the game. dir_check tests if this script is inside the game's folder
dlcs = {"mpairraces", "mpbiker", "mpchristmas2", "mpheist", "mplowrider", "mpluxe", "mpluxe2", "mppatchesng", "mpspecialraces", "mpstunt"}
patches = any(fnmatch.fnmatch(name, "patch*") for name in os.listdir(DLC_Directory))
required_dlcs = {name for name in os.listdir(DLC_Directory) if fnmatch.fnmatch(name, "patch*")}
required_dlcs |= dlcs
dir_check = False

#Checks what edition of GTAV the user's running
if os.path.isfile("GTA5.exe"):
    version=("Legacy")
    Be_version=("GTA5_BE.exe")
elif os.path.isfile("GTA5_Enhanced.exe"):
    version=("Enhanced")
    Be_version=("GTA5_Enhanced_BE.exe")

#Clears the console
def clear_console():
    os.system("clear||cls")
    return

#Scans the integrity of GTA V after a debloat
def scan_instance():
    problems = False
    print("\nScanning for any non-essential DLC files left over...")
    leftover_DLCs = [x for x in os.listdir(DLC_Directory) if x not in required_dlcs]
    if leftover_DLCs:
        problems = True
        print("\nWARNING: Leftover files were detected in the DLC folder. The following list shows the outstanding DLCs inside the dlcpacks:")
        print(*leftover_DLCs, sep=" , ")              
    else:
        print("\nAll non-essential DLCS are gone!")

    print(f"\nScanning for {Be_version}...")

    if not os.path.isfile(Be_version):
        print(f"\n{Be_version} has been removed from GTA V's directory!")
    else:
        problems = True
        print("\nWARNING: BattlEye EXE still exists in your GTA V's directory.")

    print("\nScanning for BattlEye folder...")
    if not os.path.isdir("BattlEye"):
        print("\nBattlEye folder has been removed from GTA V's directory!")
    else:
        problems = True
        print("\nWARNING: BattlEye folder still exists in your GTA V's directory.")

    print("\nChecking if any critical files are intact...")
    found = set(os.listdir(DLC_Directory))
    for f in required_dlcs: 
        if f not in found:
            problems == True
            print("\nWARNING: Some of the required DLCs are missing. The followjng DLCs are missing:")
            print(*found, sep="\n")
        else:
            print("\nNon essential files has been removed!")
            break
    if problems == False:
        print("\nDEBLOAT SUCCESSFULL! NO ERRORS FOUND!!!")
    else:
        print("\nWARNING: Scan has failed. Please verify your game folders or reinstall")
    return 

#Restore GTA V's files
def restore_instance():
    problems = False
    print(f"\nMoving {Be_version}...")
    os.chdir("DLC")
    try:
        shutil.move(Be_version, "..")
        print(f"\n{Be_version} has been moved")
    except:
        problems = True
        print(f"\nWARNING: Unable to move {Be_version}")
    try:
        print("\nMoving the BatlEye folder...")
        shutil.move("BattlEye", "..")
        print(f"\nBattlEye folder has been moved")
    except:
        problems = True
        print("\nWARNING: Unable to move BattlEye folder")

    print("\nMoving DLC folder and renaming to dlcpacks...")
    os.chdir("..")
    try:
        for item in os.listdir("DLC"):
            shutil.move(os.path.join("DLC", item), os.path.join(DLC_Directory, item))
        print("\nDLC folder now migrated to dlcpacks!")
    except:
        problems = True
        print("\nWARNING: Unable to migrate DLC folder to dlcpacks.")

    if problems == False:
        print("\nRESTORE SUCCESSFUL!!! NO ERRORS DETECTED!!!")
        shutil.rmtree("DLC")
    else:
        print("\nWARNING: Restore failed. Please verify game folders or reinstall")
    return

#Remove/Move the non-essential dlcpacks and BattlEye
def debloat_instance():
    problems = False
    if method == "remove":
        if BE_EXE_EXISTS == True:
            print(f"\nRemoving {Be_version}...")
            try:
                os.remove(Be_version)
                print(f"\n{Be_version} removed from GTA V!")
            except:
                problems = True
                print(f"\nUnable to remove {Be_version}.")
        else:
            print(f"\nSkipping {Be_version}")
        
        if BE_FOLDER_EXISTS == True:
            print("\nRemoving BattlEye folder...")
            try:
                shutil.rmtree("BattlEye")
                print(f"\nBattlEye folder removed from GTA V!")
            except:    
                problems == True
                print(f"\nUnable to remove BattlEye folder")    

            print("\nRemoving non-essential DLCs...")
        else:
            print("\nSkipping BattlEye folder")
        print("\nDeleting non-essential folders inside dlcpacks")
        try:
            for item in os.listdir(DLC_Directory):
                if item not in required_dlcs:
                    fullpath = os.path.join(DLC_Directory, item)
                    if os.path.isdir(fullpath):
                        shutil.rmtree(fullpath)
        except:
            problems = True
            print("\nERROR: Unable to delete the dlcpacks folder")

        if problems == False:
            print("\nDebloat comeplete! Now verifying if all crucial files are intact.")
            scan_instance()
        else:
            print("\nWARNING: Debloat failed. Please verify your game folders or reinstall")

    elif method == "safe":
        print("\nCreating DLC directory")
        os.makedirs("DLC", exist_ok=True)   

        if BE_EXE_EXISTS == True:
            print(f"\nNow moving {Be_version}...")
            try:
                shutil.move(f"{Be_version}", "DLC")
                print(f"\nMoved {Be_version}")
            except:
                problems = True            
                print(f"\nERROR: Unable to move {Be_version}")
        else:
            print(f"\nSkipping {Be_version}")

        if BE_FOLDER_EXISTS == True:
            print(f"\nNow moving the BattlEye folder...")
            try:
                shutil.move("BattlEye", "DLC")
                print(f"\nMoved BattlEye Folder")
            except:
                problems = True
                print("\nERROR: Unable to move the BattlEye folder")

        print("\nMoving non-essential DLCs to DLC folder...")
        try:
            all_files = os.listdir(DLC_Directory)
            for each_file in os.listdir(DLC_Directory):
                if each_file not in required_dlcs:
                    path_source_file = os.path.join(DLC_Directory, each_file)
                    path_target_file = os.path.join("DLC", each_file)
                    shutil.move(path_source_file, path_target_file)
        except:
            problems = True
            print("\nERROR: Unable to move the dlcpacks folder")

        if problems == False:
            print("\nMIGRATION COMPLETED. Now verifying if all crucial files are intact.")
            scan_instance()
        else:
            print("\nMigration failed. If ")
    return          


clear_console()
try:
    #Checks if the scripts running inside the game's directory
    if os.path.isdir(DLC_Directory):
        dir_check = True
    else:
        print("ERROR: You are not inside a GTA V Folder, or the dlcpacks folder is gone. Please move this script inside your game's directory, and try again.")
        input("Press Enter to leave: ")

    while dir_check:
        print("Los Santos Cleaning Service by ehjr5u")
        print("-------------------------------------")
        print()

        #Lists running
        print(f"Version Running: {version}")
        print()
        #Choose your option
        print("Options:")
        print("1: Debloat your GTA V instance.")
        print("2: Restore GTA V.")
        print("3: About & Disclaimer.")
        print("0: Quit.")
        option = input("Select your option: ")
        
        if option == "0":
            print("\nBye bye!")
            break

        #Debloat GTA V
        elif option == "1":
            clear_console()
            print("CAUTION: You are about to debloat GTA V. This script will remove most dlcpacks, and disable BattlEye.")
            print("NOTE: Once done, you will not be able to play GTA Online without restoring")
            confirmation_debloat = input("Are you sure you want to continue? (y/n) [n]: ")
            if confirmation_debloat.strip().lower() in ["y", "yes"]:
                print("\nScanning required files...")
                #Scans for BattlEye EXE and folder
                if os.path.isfile(Be_version):
                    print("\nBattlEye EXE exists!")
                    BE_EXE_EXISTS = True
                else:
                    print("\nBattlEye EXE does not exist")
                    BE_EXE_EXISTS = False

                if os.path.isdir("BattlEye"):
                    print("\nBattlEye folder exists!")
                    BE_FOLDER_EXISTS = True
                else:
                    print("\nBattlEye does not exist")
                    BE_FOLDER_EXISTS = False

                #this scan will check if the dlcpack directory exist, and scans the required dlcs to run the game
                if os.path.isdir(DLC_Directory):
                    print("\ndlcpacks folder exists. Scanning for required files...")
                    if all(os.path.exists(os.path.join(DLC_Directory, f)) for f in required_dlcs):
                        print("\nAll required files are inside the directory!")
                        print("\nScanning for patches...")
                        matches = (fnmatch.fnmatch(name, "patch*") for name in os.listdir(DLC_Directory))
                        if matches:
                            print("\npatch folders exists!")
                        else:
                            print("\nno patch folders detected")
                        print("\nScanning for non-essential DLCs...")
                        leftover_DLCs = [x for x in os.listdir(DLC_Directory) if x not in required_dlcs]
                        if leftover_DLCs:
                            print("\nNon-essential DLCs are detected in the DLC folder!")
                            print("\nScript is ready to debloat!")
                        else:
                            print("\nWARNING: Non-essential DLCs were not detected in the folder")
                            exit_state = input("\nThis might assume you already ran the debloater before. Press Enter to leave, or type 'menu' to return to the main menu: ")
                            if exit_state.strip().lower() in ["menu"]:
                                clear_console()
                                print("Returning to the main menu...\n") 
                                continue
                            else:
                                print("Bye bye!")
                                break                            
                    else:
                        print("\nWARNING: Your dlcpacks directory is missing some of the required dlcs to run the game. You may need to use the restore function (2) to get those back, or verify game files")
                        exit_state = input("\nPress Enter to leave, or type 'menu' to return to the main menu: ")
                        if exit_state.strip().lower() in ["menu"]:
                            clear_console()
                            print("Returning to the main menu...\n") 
                            continue
                        else:
                            print("Bye bye!")
                            break        

                        break 

            elif confirmation_debloat.strip().lower() in ["no","n"]:
                clear_console()
                print("\nReturning to the main menu...")
                continue
            else:
                clear_console()
                print("Invalid Input, Returning to the main menu for your safety. \n")
                continue                       

            #Final confirmation with options
            print("\nYou can also perform a dry-run where all of non-essential DLCs and BattlEye EXE will be located in a folder called 'DLC'. \nIf things don't work, start this script again and select (2)")
            while True:
                Dry_run = input("\nDo you want to remove all of the bloat now perform a dry-run, or return to the menu? (safe/REMOVE) [menu]: ")
                if Dry_run.strip().lower() == "safe":
                    clear_console()
                    print("Now performing a dry-run...")                
                    method = "safe"
                    debloat_instance()
                    break

                elif Dry_run == ("REMOVE"):
                    clear_console()
                    print("Now debloating GTA V...")
                    method = "remove"
                    debloat_instance()
                    break

                elif Dry_run.strip().lower() in ["menu"]:
                    print("Now returning to the main menu\n")
                else:
                    print("\nInvalid input. If you wish to debloat, make sure you say it in all caps.")
                    continue

            exit_state = input("Press enter to leave, or type 'menu to return to the main menu: ")
            if exit_state.strip().lower() in ["menu"]:
                clear_console()
                print("Returning to the main menu...\n") 
                continue
            else:
                break    
            
        #"Re-bloat" GTA V
        elif option == "2":
            clear_console()
            print("Have your DLC folder ready either locally, or downloaded from Internet Archive. This will take your inputted archive file and restore everything.")
            print(f"\n- If stored locally, make sure you place {Be_version} and the BattlEye folder along with the rest of your dlcpacks, and rename your backup folder to 'DLC' in order for this script to recognize it")
            print("\n- If your archive was from the Internet Archive [link is in (3) from the main menu], extract it and place the DLC folder inside")
            print("\n- If the script can't find your archive, it will loop itself. Allowing you to try again")

            #If the archive folder is not there, it will repeat until the user gets it working, or quits
            while True:
                DLC_Found = False
                input_archive = input("\nPress enter to restore or type 'quit' to return to the menu: ")
                if input_archive == "quit":
                    clear_console()
                    print("Returning to the main menu...\n")
                    break
                elif input_archive == "":
                    print("\nLooking for DLC folder...")
                    if os.path.isdir("DLC"):
                        print("\nDLC does exist!")
                        DLC_Directory = True
                        break
                    else:
                        print("\nDirectory does not exist. Please input a DLC folder")
                        continue
                else:
                    print("\nInvalid Input. Please try again.")
                    continue

            #Confirms if the user wants to restore GTA V
            if DLC_Found == True:
                confirmation_restore = input("\nDo you want to restore your GTA V instance? (y/n) [y]: ")
                if confirmation_restore.strip().lower() in ["y", "yes"] or confirmation_restore == "":
                    clear_console()
                    print("Now Restoring...")
                    restore_instance() 
                elif confirmation_restore.strip().lower() in ["n", "no"]:
                    clear_console()
                    print("Returning to the main menu...\n")               

                exit_state = input("\nPress Enter to leave, or type 'menu' to return to the main menu: ")
                if exit_state.strip().lower() == "menu":
                    clear_console()
                    print("Returning to the main menu...\n")                    
                    continue
                else:
                    print("Bye bye!")
                    break

        #Script infromation. The boring crap
        elif option == "3":
            clear_console()
            print("Los Santos Cleaning Service (LSCS) allows you to either debloat, or restore your GTA V instance. \nOnly run this if you have no intentions to use GTA Online (eg: modding, singeplayer, etc.), or use Linux as it can take a toll on storage.")
            print("\nDISCLAIMER: This script is intended to be used for debloating GTA V. \nYou are on your own if you intend to use this script outside the game, or lose critical files from running it. \nLSCS is not associated with Rockstar Games")
            print("\nAlways backup your instance if you are concerend about losing data.")
            print("\nIf you require a backup, here's the link to my archive: ###PLACEHOLDER###") #PLACEHOLDER. REPLACE WHEN DONE
            input("\nPress Enter to return to the main menu: ")
            clear_console()
            continue

        else:
            clear_console()
            print("ERROR: Invalid input. Please try a different option")
            print()
            continue
            
except KeyboardInterrupt:
    print("\n\nKeyboard interrupted. Bye bye!")
