import argparse
import os
from dotenv import load_dotenv
from src.presentation_parser import PresentationParser
from src.inconsistency_detector import InconsistencyDetector

def main():
    """
    Main function to run the presentation analysis.
    """
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("No Google API key found. Please set the GOOGLE_API_KEY environment variable in a .env file.")

    parser = argparse.ArgumentParser(description="Analyze a PowerPoint presentation for inconsistencies.")
    parser.add_argument("ppt_path", help="The path to the PowerPoint presentation file (.pptx).")
    args = parser.parse_args()

    print("Starting presentation analysis...")

    # Parse the presentation
    parser = PresentationParser(args.ppt_path)
    slides_data = parser.extract_data()

    # Detect inconsistencies
    detector = InconsistencyDetector(api_key)
    analysis_result = detector.analyze(slides_data)

    # Print the results
    print("\n--- Inconsistency Analysis Report ---")
    print(analysis_result)
    print("--- End of Report ---\n")

if __name__ == "__main__":
    main()
