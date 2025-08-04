import os
import time
import google.generativeai as genai

# Configure the Gemini API
try:
    # Get the API key from the environment variable
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    if not GEMINI_API_KEY:
        # Fallback to older name if new one isn't found
        GEMINI_API_KEY = os.environ.get('GOOGLE_API_KEY')
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")
    
    genai.configure(api_key=GEMINI_API_KEY)

except Exception as e:
    print(f"❌ Error configuring API client: {e}")
    exit()

# Get the local video file path
video_filename = input("Enter the path to the video file: ")

# Check if the file exists
if not os.path.exists(video_filename):
    print(f"❌ Error: File not found at {video_filename}")
else:
    # Upload video to Gemini
    print("📤 Uploading video to Gemini...")
    try:
        # Use the latest method for file upload
        video_file = genai.upload_file(video_filename)
        print(f"✅ Uploaded: {video_file.name}")

        # Poll until the video file is completely processed
        while video_file.state.name == "PROCESSING":
            print("⌛ Waiting for video processing...")
            time.sleep(10)
            video_file = genai.get_file(video_file.name)

        if video_file.state.name == "FAILED":
            raise RuntimeError("❌ Video processing failed.")
        
        print(f"✅ Video processing complete. File state: {video_file.state.name}")

        # Run Gemini LLM
        model = genai.GenerativeModel("gemini-1.5-pro")

        prompt = (
            """
        # Role & Objective
        You are a professional Business Analyst. Your task is to analyze a customer demonstration video and transform it into a highly detailed, replicable, step-by-step Standard Operating Procedure (SOP).

        # Video Context
        This video is an hour-long customer demonstration of [**Insert Software/Platform Name Here**], showcasing the complete workflow for [**Describe the workflow's goal, e.g., 'creating a new marketing campaign from scratch'**].

        # Core Instructions
        Your primary task is to break down the entire video content based on logical **workflow stages** or **functional modules**, not strictly by time. For each stage/module, you must provide the following information:

        1.  **Stage Title:** Provide a clear and descriptive title for this phase of the operation (e.g., "Step 1: Creating and Configuring a New Customer Account").

        2.  **Objective:** Summarize the main goal of this stage in a single sentence.

        3.  **Key Steps:**
            * Use a numbered list to detail each specific action taken.
            * **Describe actions precisely**: For example, "Navigate to the 'Accounts' tab on the left sidebar, then click the 'New' button in the top-right corner," instead of a vague "He then created a new account."
            * **Specify UI elements**: Mention the names of buttons, menu items, tabs, and fields that are interacted with.
            * **Record inputs and configurations**: If the presenter types specific text, selects particular options, or sets certain parameters, document them exactly.
            * **Include an approximate timestamp**: At the end of each key step, add the approximate time it occurs in the video using the `(HH:MM:SS)` format for easy reference.

        4.  **Important Notes/Explanations:** Document any tips, best practices, warnings, or explanations the presenter provides about why a certain action is performed in a specific way.

        5.  **Outcome:** Describe the result or the state of the system/interface after this stage is completed.

        # Output Format
        Please use clean Markdown formatting to structure the output, ensuring the final document is well-organized and easy to read. At the very beginning of the summary, provide a "**Core Workflow Overview**" section that lists all the main stage titles for a quick high-level summary.
        """
        )

        response = model.generate_content([video_file, prompt])

        print("\n📄 Gemini Summary Output:\n")
        print(response.text)
        with open("output.md", "w", encoding="utf-8") as f:
            f.write(response.text)
        

    except Exception as e:
        print(f"An error occurred during video processing: {e}")
