# Virtual-Study-Plan-Assistant

A lightweight Python CLI app that lets you track your study progress, and receive personalised AI-powered motivational messages via Hugging Face models.

## Features

- Input as many subjects and allocated study times as you want
- Calculates optimal break times for your study sessions
- Tracks your total planned and completed study time
- Summarises your plan and completion status
- Connects securely to the Hugging Face Inference API to generate a motivational message using the latest free/open LLMs
- Keeps your API key private using a `.env` file

## Usage

1. **Install dependencies:**
    ```
    pip install huggingface_hub
    ```

2. **Set up your Hugging Face Access Token:**
    - Go to [Hugging Face](https://huggingface.co/) > Profile > Access Tokens
    - Click "Generate New Token" and select "Make calls to the serverless Inference API"
    - Copy the token and paste it into a `.env` file in the root of your repo (just the raw string, no quotes or variable name).

3. **Run the program:**
    ```
    python study_assistant.py
    ```
    and follow on-screen prompts.

4. **Example CLI Session:**
    ```
    Enter subject name: Math
    Enter time allocated for Math: 90
    Enter subject name: Science
    Enter time allocated for Science: 120
    Enter subject name: 
    subjects = {'Math': 90, 'Science': 120}
    Your study plan:
    Math: 90 minutes
    Science: 120 minutes
    Total study time: 210 minutes
    Total time including breaks: 270 minutes
    Enter time spent studying: 150
    You have completed 71.43% of your planned study time.
    (Motivational message from AI will appear here)
    ```

## Model Info

- By default, uses a free/model that supports open access (like `Qwen3-Coder-480B-A35B-Instruct` or other Hugging Face serverless inference chat-compatible models).
- To use other models, specify their IDs in your code and confirm they are supported by the [Hugging Face Inference API](https://huggingface.co/models?pipeline_tag=text-generation&sort=downloads).

## Security

- **Never upload or share your `.env` file or API keys.**
- The `.gitignore` should contain `.env` to avoid accidental leaks.

## License

MIT License.

---

