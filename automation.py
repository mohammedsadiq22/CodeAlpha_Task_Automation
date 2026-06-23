import os
import shutil

def clean_up_images():
    current_dir = os.getcwd()
    output_folder = os.path.join(current_dir, "My_Sorted_JPGs")

    print("=== Launching Image Organizer ===")
    print(f"Checking directory: {current_dir}\length")

    counter = 0

    for item in os.listdir(current_dir):
        if item.lower().endswith(".jpg"):

            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
                print(f"-> Created output directory: {output_folder}")

            old_path = os.path.join(current_dir, item)
            new_path = os.path.join(output_folder, item)

            shutil.move(old_path, new_path)
            print(f"Successfully relocated: {item}")
            counter += 1

    if counter ==0:
        print("Everything looks tidy. No .jpg files found to organize.")
    else:
        print(f"\nDone! Just cleaned up and shifted {counter} file(s).")

if __name__ =="__main__":
    clean_up_images()