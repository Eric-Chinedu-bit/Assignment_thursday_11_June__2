import os

folder_location = r"C:\Users\HomePC\Desktop\Assignment_thursday_11_June__2"

images = [file for file in os.listdir(folder_location)
        if file.lower().endswith((".jpg"))]

for index, image in enumerate(images, start = 1):
    old_path  = os.path.join(folder_location, image)
    
    extension = os.path.splitext(image)[1]
    
    new_name = f"etc_{index:02}{extension}"
    new_path = os.path.join(folder_location, new_name)
    
    os.rename(old_path, new_path)
    print(f"Renamed: {image} → {new_name}")
    
print("All images successfully renamed.") 