# AI-Powered Presentation Inconsistency Detector

This tool analyzes PowerPoint presentations to find factual and logical inconsistencies across slides. It leverages a generative AI model to understand the content of the presentation, including text and images, and identify conflicts.

## Features

- **Text Analysis**: Extracts and analyzes all text from the presentation slides.
- **Image Analysis**: Extracts images from slides and uses a multi-modal AI model to understand their content.
- **Inconsistency Detection**: Identifies various types of inconsistencies:
  - **Conflicting Numerical Data**: Mismatched numbers, such as revenue figures or percentages.
  - **Contradictory Textual Claims**: Statements that contradict each other.
  - **Timeline Mismatches**: Conflicting dates or forecasts.
  - **Text-Image Discrepancies**: Inconsistencies between the text on a slide and the accompanying images.
- **Structured Output**: Provides a clear, slide-by-slide report of the detected inconsistencies.

## How It Works

The tool is built with a modular architecture, making it easy to extend and improve.

1.  **Presentation Parser (`src/presentation_parser.py`)**: This module is responsible for reading the `.pptx` file. It iterates through each slide and extracts two main types of content:

    - **Text**: All textual content from text boxes and shapes.
    - **Images**: All images are extracted and saved to a local directory for further analysis.

2.  **Inconsistency Detector (`src/inconsistency_detector.py`)**: This is the core of the tool. It takes the extracted data from the parser and uses the Gemini 1.5 Flash model via the `langchain` library to perform the analysis. It constructs a detailed prompt for the AI model, including the text and images from each slide, and asks it to identify inconsistencies.

3.  **Main Script (`main.py`)**: This script orchestrates the process. It handles command-line arguments to get the path to the presentation, loads the necessary API keys, and then calls the parser and detector in sequence. Finally, it prints the analysis report to the terminal.

## Limitations

- **API Key Required**: The tool requires a Google API key with access to the Gemini models.
- **Model Accuracy**: The accuracy of the inconsistency detection is dependent on the capabilities of the underlying AI model. While powerful, it may not catch every single inconsistency, and it might occasionally produce false positives.
- **Image Quality**: The tool's ability to understand images depends on their quality and clarity. Low-resolution or ambiguous images may lead to less accurate analysis.
- **Internet Connection**: An active internet connection is required to communicate with the Google AI API.
- **Processing Time**: Analyzing large presentations with many high-resolution images can be time-consuming.

## Getting Started

### Prerequisites

- Python 3.7+
- A Google API key for Gemini models. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Princekumarofficial/ppt-analzer
    cd ppt-alalyzer
    ```

2.  **Install the required dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your environment variables:**
    - Create a file named `.env` in the root of the project directory.
    - Add your Google API key to the `.env` file:
      ```
      GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
      ```

### Usage

Run the script from your terminal, providing the path to the PowerPoint presentation you want to analyze.

```bash
python main.py /path/to/your/presentation.pptx
```

The script will then process the presentation and print a report of any inconsistencies it finds.
