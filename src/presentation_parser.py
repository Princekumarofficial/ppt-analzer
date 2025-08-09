from pptx import Presentation
from PIL import Image
import io
import os

class PresentationParser:
    """
    Parses a PowerPoint presentation to extract text and images from each slide.
    """
    def __init__(self, ppt_path):
        """
        Initializes the PresentationParser with the path to the PowerPoint file.

        Args:
            ppt_path (str): The path to the .pptx file.
        """
        self.ppt_path = ppt_path
        self.presentation = Presentation(ppt_path)
        self.slides_data = []

    def extract_data(self):
        """
        Extracts text and images from each slide in the presentation.
        """
        if not os.path.exists('slides_images'):
            os.makedirs('slides_images')

        for i, slide in enumerate(self.presentation.slides):
            slide_text = []
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    slide_text.append(shape.text)
            
            slide_images = []
            for shape in slide.shapes:
                if shape.shape_type == 13:  # Picture
                    image = shape.image
                    image_bytes = image.blob
                    img = Image.open(io.BytesIO(image_bytes))
                    image_path = f"slides_images/slide_{i+1}_image_{len(slide_images)+1}.png"
                    img.save(image_path)
                    slide_images.append(image_path)

            self.slides_data.append({
                "slide_number": i + 1,
                "text": "\n".join(slide_text),
                "images": slide_images
            })
        return self.slides_data

