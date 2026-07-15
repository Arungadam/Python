import cv2
import numpy as np

# Load the image safely
image = cv2.imread(r"Open cv\WhatsApp Image 2026-02-22 at 3.08.21 PM.jpeg")

if image is None:
    print("Error: Could not load the image. Check your file path!")
    exit()

new = cv2.resize(image, (460, 460))

# Array to store all generated images
saved_images = []

def Gray():
    gray = cv2.cvtColor(new, cv2.COLOR_BGR2GRAY)
    saved_images.append(gray)
    cv2.imshow("Gray Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def rgb():
    rgb_img = cv2.cvtColor(new, cv2.COLOR_BGR2RGB)
    saved_images.append(rgb_img)
    cv2.imshow("RGB Image", rgb_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def hsv():
    hsv_img = cv2.cvtColor(new, cv2.COLOR_BGR2HSV)
    saved_images.append(hsv_img)
    cv2.imshow("HSV Image", hsv_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def blur():
    i = int(input("Blur Value (Odd number only, e.g., 3, 5, 7): "))
    if i % 2 == 0 or i <= 0:
        i = max(3, i + 1 if i % 2 == 0 else i)
        
    blur_img = cv2.GaussianBlur(new, (i, i), 0)
    saved_images.append(blur_img)
    cv2.imshow("Blur Image", blur_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def Brightness():
    bri = int(input("Enter Brightness (-255 to 255): "))
    bright = cv2.convertScaleAbs(new, beta=bri)
    saved_images.append(bright)
    cv2.imshow("Brightness Image", bright)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def Contrast():
    con = float(input("Contrast Value (e.g., 1.0 to 3.0): "))
    contrast = cv2.convertScaleAbs(new, alpha=con)
    saved_images.append(contrast)
    cv2.imshow("Contrast Image", contrast)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Main Program Loop
while True:
    print("\nPHOTO EDITOR")
    print("Welcome to image Editor")
    print("1. GrayScale Image")
    print("2. RGB Image")
    print("3. HSV image")
    print("4. Blur Image")
    print("5. Brightness")
    print("6. Contrast")
    print("7. Display All Saved Images & Exit")

    choose = int(input("Enter Your Choice :"))

    if choose == 1:
        Gray()
        print("GrayScale Image Successful")
    elif choose == 2:
        rgb()
        print("RGB image Successful")
    elif choose == 3:
        hsv()
        print("HSV Image Successful")
    elif choose == 4:
        blur()
        print("Blur Image Successful")
    elif choose == 5:
        Brightness()
        print("Brightness Image Successful")
    elif choose == 6:
        Contrast()
        print("Contrast Image Successful")
    elif choose == 7:
        if len(saved_images) == 0:
            print("\nNo images have been saved yet!")
        else:
            print(f"\nDisplaying {len(saved_images)} saved images side-by-side...")
            
            # Formatted list to hold color-standardized images
            processed_stack_list = []
            
            for img in saved_images:
                # Fix: Check if image is Grayscale (2 dimensions instead of 3)
                if len(img.shape) == 2:
                    # Convert to BGR so it has 3 channels to match the color images
                    img_color_ready = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
                    processed_stack_list.append(img_color_ready)
                else:
                    processed_stack_list.append(img)
            
            # Fix: Pass the actual processed image array list to hstack
            stack = np.hstack(processed_stack_list)
            
            # Fix: Display the single consolidated image strip outside the loop
            cv2.imshow("All Saved Edits Side-by-Side", stack)
            
            print("Click on the image window and press any key to close and exit.")
            cv2.waitKey(0)          # Keeps the window open
            cv2.destroyAllWindows() # Safely shuts down memory
        break
