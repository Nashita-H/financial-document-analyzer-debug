## Importing libraries
import os
from crewai.tools import BaseTool
from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

# Search Tool
search_tool = SerperDevTool()

# Financial Document Reader Tool
class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads financial PDF documents and extracts cleaned text"

    def _run(self, path: str = "data/sample.pdf") -> str:
        """
        Reads a PDF file and returns cleaned text.
        """

        if not os.path.exists(path):
            return f"File not found at path: {path}"

        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""

        for doc in docs:
            content = doc.page_content

            # Clean extra whitespace
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        return full_report
# Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "Investment Analysis Tool"
    description: str = "Analyzes financial document data and gives investment insights"

    def _run(self, financial_document_data: str) -> str:
        processed_data = financial_document_data.replace("  ", " ")

        # Placeholder logic
        return "Investment analysis functionality to be implemented"

# Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "Risk Assessment Tool"
    description: str = "Analyzes financial document data and provides risk assessment"

    def _run(self, financial_document_data: str) -> str:
        return "Risk assessment functionality to be implemented"