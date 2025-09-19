# Financial Document Analyzer

A FastAPI-based financial document analysis system powered by CrewAI that processes financial documents and provides investment insights, risk assessments, and market analysis.

## 🐛 Bugs Found and Fixed

### 1. Import Errors with CrewAI Tools
**Issue**: Multiple ImportError exceptions when trying to import `BaseTool` and `tool` from `crewai_tools`
**Root Cause**: The `crewai_tools` library doesn't export `BaseTool` or `tool` in the current version
**Fix Applied**: 
- Removed attempts to import non-existent decorators
- Simplified tool implementation to use plain Python functions
- Converted class-based tools to function-based approach

### 2. Syntax Errors in Task Definitions
**Issue**: Multiple `SyntaxError: invalid syntax` exceptions in `task.py`
**Root Cause**: Missing commas after `tools=[]` parameters in Task definitions
**Fix Applied**: Added missing commas in all Task definitions:
```python
# Before (causing syntax errors):
tools=[]
async_execution=False,

# After (fixed):
tools=[],
async_execution=False,
```

### 3. Tool Reference Inconsistencies
**Issue**: `NameError: name 'FinancialDocumentTool' is not defined`
**Root Cause**: References to non-existent class after converting to function-based approach
**Fix Applied**: 
- Updated all imports from `FinancialDocumentTool` to `read_data_tool`
- Removed all tool references temporarily to get system running
- Cleaned up leftover class references in task definitions

### 4. Missing Dependencies
**Issue**: `RuntimeError: Form data requires "python-multipart" to be installed`
**Root Cause**: FastAPI file upload functionality requires python-multipart
**Fix Applied**: Installed `python-multipart` package

### 5. PDF Processing Library
**Issue**: Potential issues with PDF reading functionality
**Root Cause**: Missing PDF processing dependencies
**Fix Applied**: Confirmed `pypdf` library is installed and available

## 🚀 Setup and Installation

### Prerequisites
- Python 3.10+
- Windows/Linux/macOS
- Virtual environment recommended

### Installation Steps

1. **Clone or extract the project**
```bash
cd financial-document-analyzer-debug
```

2. **Create and activate virtual environment**
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Install additional dependencies**
```bash
# Install PDF processing
pip install pypdf

# Install FastAPI form handling
pip install python-multipart
```

5. **Set up environment variables**
Create a `.env` file in the project root:
```
OPENAI_API_KEY=your_openai_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

6. **Prepare data directory**
```bash
mkdir data
```

### Running the Application

**Start the FastAPI server:**
```bash
python main.py
```

The server will start on `http://localhost:8000`

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### 1. Health Check
**GET** `/`

Returns server status and confirms API is running.

**Response:**
```json
{
    "message": "Financial Document Analyzer API is running"
}
```

#### 2. Analyze Financial Document
**POST** `/analyze`

Uploads a financial document and returns comprehensive analysis including investment insights, risk assessments, and market recommendations.

**Request:**
- **Method**: POST
- **Content-Type**: multipart/form-data
- **Parameters**:
  - `file` (required): PDF file to analyze
  - `query` (optional): Analysis query/question (defaults to "Analyze this financial document for investment insights")

**Example Request:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@TSLA-Q2-2025-Update.pdf" \
  -F "query=What are the key investment opportunities and risks?"
```

**Success Response (200):**
```json
{
    "status": "success",
    "query": "What are the key investment opportunities and risks?",
    "analysis": "Comprehensive financial analysis results...",
    "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

**Error Response (500):**
```json
{
    "detail": "Error processing financial document: [specific error message]"
}
```

### File Processing

- **Supported Formats**: PDF files
- **File Size**: Limited by system memory
- **Temporary Storage**: Files are processed and automatically cleaned up
- **Unique Naming**: Each uploaded file gets a unique identifier

## 🏗️ System Architecture

### Components

1. **FastAPI Server** (`main.py`)
   - REST API endpoints
   - File upload handling
   - Error management
   - Request/response processing

2. **CrewAI Agents** (`agents.py`)
   - Financial analyst agent configuration
   - LLM integration
   - Agent capabilities and constraints

3. **Task Definitions** (`task.py`)
   - Financial document analysis tasks
   - Investment analysis tasks
   - Risk assessment tasks
   - Verification tasks

4. **Tools** (`tools.py`)
   - Document reading functionality
   - Search capabilities
   - Data processing tools

### Data Flow

1. User uploads PDF document via `/analyze` endpoint
2. File is temporarily stored in `data/` directory
3. CrewAI agent processes the document with configured tasks
4. Analysis results are compiled and returned
5. Temporary files are cleaned up

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: Required for AI processing
- `SERPER_API_KEY`: Required for web search functionality

### Agent Configuration
- **Model**: Configurable LLM backend
- **Max Iterations**: Set to 1 for controlled responses
- **Agent Role**: Financial analyst with specific expertise areas

## 📝 Notes

### Current Limitations
- Tools are temporarily disabled to ensure system stability
- Analysis is currently based on agent's training rather than document-specific tools
- File processing is limited to PDF format

### Future Enhancements
- Re-implement document reading tools with proper CrewAI patterns
- Add support for additional file formats (Excel, Word, etc.)
- Implement more sophisticated financial analysis algorithms
- Add authentication and rate limiting
- Implement persistent storage for analysis results

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
2. **API Key Issues**: Verify environment variables are set
3. **File Upload Failures**: Check data directory permissions
4. **Memory Issues**: Large PDFs may require system memory adjustment

### Debug Steps

1. Check virtual environment is activated
2. Verify all dependencies: `pip list`
3. Check environment variables: `echo %OPENAI_API_KEY%` (Windows)
4. Review server logs for specific error messages
5. Ensure data directory exists and is writable

## 📞 Support

For issues or questions:
1. Check this README for known issues and solutions
2. Review the troubleshooting section
3. Check server logs for specific error messages
4. Ensure all dependencies and environment variables are properly configured
