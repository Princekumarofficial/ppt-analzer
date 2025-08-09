from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, SystemMessage
import base64
import mimetypes

class InconsistencyDetector:
    """
    Analyzes presentation data to find inconsistencies using a generative AI model.
    """
    def __init__(self, api_key):
        """
        Initializes the InconsistencyDetector with the Google API key.

        Args:
            api_key (str): The Google API key for the generative AI model.
        """
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=api_key)
        self.system_prompt = """You are an expert at analyzing presentations. Your task is to identify factual and logical inconsistencies across the slides. 
        Look for:
        - Conflicting numerical data (e.g., revenue figures that don’t match, percentages that don’t add up).
        - Contradictory textual claims (e.g., “market is highly competitive” vs “few competitors”).
        - Timeline mismatches (e.g., dates or forecasts that conflict).
        - Inconsistencies between text and images.

        Please provide a clear and structured output, referencing the slide numbers and the nature of each issue you find. If no inconsistencies are found, state that clearly.
        """

    def analyze(self, slides_data):
        """
        Analyzes the extracted slide data for inconsistencies.

        Args:
            slides_data (list): A list of dictionaries, where each dictionary represents a slide.

        Returns:
            str: A string containing the analysis of inconsistencies.
        """
        messages = [SystemMessage(content=self.system_prompt)]
        
        for slide in slides_data:
            slide_content = f"Slide {slide['slide_number']}:\n"
            slide_content += f"Text: {slide['text']}\n"
            
            if slide['images']:
                image_parts = []
                for image_path in slide['images']:
                    with open(image_path, "rb") as image_file:
                        encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
                        mime_type, _ = mimetypes.guess_type(image_path)
                        if mime_type is None:
                            mime_type = "image/png" # Default mime type
                        image_parts.append({
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{encoded_string}"
                            }
                        })
                messages.append(HumanMessage(content=[{"type": "text", "text": slide_content}] + image_parts))
            else:
                messages.append(HumanMessage(content=slide_content))

        response = self.llm.invoke(messages)
        return response.content
