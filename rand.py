from PIL import Image
import hashlib
import cv2



def strFromImage(image_path):
    try:
        img = Image.open(image_path)
        width, height = img.size

        long_string = ""

        # Loop through every pixel in the image
        for x in range(width):
            for y in range(height):
                pixel_value = img.getpixel((x, y))
                long_string += f"{pixel_value[0]}{pixel_value[1]}{pixel_value[2]}"

        return long_string

    except Exception as e:
        print(f"Error processing image: {e}")
        return None


#Hash the given string, turn it to hex, to then turn it to an integer
def numFromString(long_string):
    hash_object = hashlib.md5(long_string.encode())
    hash_hex = hash_object.hexdigest()
    hash_int = int(hash_hex, 16)
    random_number = (hash_int % 1000) + 1  # Ensure the number is between 1 and 1000
    
    return random_number


# Capture a frame and save it as picture.jpg
def capture_image(filename):
    cap = cv2.VideoCapture(0)
    
    ret, frame = cap.read()
    cv2.imwrite(filename, frame)
    print(f"Image saved as {filename}")

    cap.release()
    cv2.destroyAllWindows()


capture_image('picture.jpg')
image_path = 'picture.jpg'  
result_string = strFromImage(image_path)

print(f'Generated string length: {len(result_string)}')
random_number = numFromString(result_string)
print(f'{random_number}')