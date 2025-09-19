## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import tools
from crewai_tools import SerperDevTool

## Creating search tool
search_tool = SerperDevTool()

# Import required libraries for PDF processing
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

## Creating custom pdf reader tool
from typing import Optional

def read_data_tool(path: Optional[str] = None) -> str:
    if path is None:
        path = 'data/sample.pdf'
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """
        try:
            # Initialize PDF reader
            reader = PdfReader(path)
            
            full_report = ""
            for page in reader.pages:
                # Extract text from each page
                content = page.extract_text()
                
                # Clean and format the financial document data
                if content:
                    # Remove extra whitespaces and format properly
                    while "\n\n" in content:
                        content = content.replace("\n\n", "\n")
                        
                    full_report += content + "\n"
            
            return full_report if full_report else "No text content found in PDF"
            
        except FileNotFoundError:
            return f"Error: PDF file not found at path: {path}"
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

# The tool is already decorated and ready to use

## Creating Investment Analysis Tool
class InvestmentTool:
    async def analyze_investment_tool(financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data
        
        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1
                
        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool:
    async def create_risk_assessment_tool(financial_document_data):        
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"