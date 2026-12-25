# Job Description Skill Extractor

An LLM-powered application that analyzes a job description and extracts explicitly mentioned skills, required experience, and educational qualifications using **Python, LangChain, Google Gemini, and Streamlit**.

The application generates structured JSON output and handles missing information without intentionally inferring or inventing qualifications.

## Project Overview

The Job Description Skill Extractor helps users quickly identify important information from job descriptions.

Users can paste a complete job description into the application. The system analyzes the text using Google Gemini and returns three key details:

- **Skills:** Technical and other explicitly mentioned job-related skills.
- **Experience:** Required years of experience.
- **Education:** Required educational qualifications.

The extracted information is displayed in a simple Streamlit interface and can be downloaded as a JSON file.

## Features

- Extracts explicitly mentioned skills from job descriptions.
- Identifies required work experience.
- Extracts educational qualifications.
- Uses separate extraction chains for each field.
- Implements parallel execution using LangChain's `RunnableParallel`.
- Generates structured JSON output.
- Handles missing information without making assumptions.
- Provides a user-friendly Streamlit interface.
- Supports JSON output download.
- Uses Google Gemini for language understanding.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | LLM application development |
| Google Gemini | Job description analysis |
| Pydantic | Structured output validation |
| dotenv | Environment variable management |
| JSON | Structured output format |

## Project Structure

```text
job-description-skill-extractor/
│
├── app.py
├── extractor.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── notebooks/
│   └── Job_Description_Skill_Extractor.ipynb
│
└── .streamlit/
    └── config.toml
```

## Notebook

The `notebooks/` folder contains the original Google Colab notebook used to develop and test the Job Description Skill Extractor.

**Job_Description_Skill_Extractor.ipynb** includes:

- Gemini API configuration.
- LangChain model initialization.
- Prompt templates for skills, experience, and education.
- Individual extraction chains.
- Parallel execution using `RunnableParallel`.
- Structured output parsing and validation.
- Test cases for different job descriptions.
- JSON output generation.

## Application Workflow

1. User enters a complete job description.
2. The application sends the text to the extraction system.
3. Google Gemini processes the job description.
4. LangChain executes three extraction chains in parallel.
5. Pydantic validates the extracted information.
6. The application displays the extracted skills, experience, and education.
7. The user can download the result in JSON format.

## Expected JSON Output

```json
{
  "skills": [
    "Python",
    "SQL",
    "Django",
    "REST APIs",
    "Git"
  ],
  "experience": "2 years",
  "education": "Bachelor's degree in Computer Science or IT."
}
```

### Missing Information Handling

The application follows these rules:

- If no skills are mentioned, return an empty list `[]`.
- If experience is not mentioned, return `"not_available"`.
- If education is not mentioned, return `"not_available"`.
- Do not infer or generate qualifications that are not explicitly stated in the job description.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shrutiscoding/job-description-skill-extractor.git
```

### 2. Navigate to the Project Folder

```bash
cd job-description-skill-extractor
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your actual API key or `.env` file to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing

The application was tested using different job description scenarios:

1. Complete job description containing skills, experience, and education.
2. Job description containing only skills.
3. Job description containing multiple skills and an experience range.
4. Job description containing only educational qualifications.
5. Job description without relevant skills, experience, or education.

These test cases help verify extraction accuracy and missing-information handling.

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- The application does not require API keys to be hardcoded in source files.

## Future Enhancements

- Support for PDF and DOCX job description uploads.
- Resume and job description matching.
- Skill gap identification.
- Job role recommendations.
- Downloadable extraction reports.

## Author

**Shruti Chougale**

B.Tech – Computer Science

## License

This project is developed for educational and internship purposes.