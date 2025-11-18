# utils.py: Helper for visualization and saving result images

import matplotlib.pyplot as plt
from PIL import Image

def display_save_result(result, out_path):
    """
    Visualizes detection result and saves image.
    """
    result_img = result.plot()
    img = Image.fromarray(result_img)
    img.save(out_path)
    plt.imshow(img)
    plt.axis('off')
    plt.title('YOLOv8 Detection Output')
    plt.show()
    print(f"Result saved to: {out_path}")
