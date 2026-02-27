from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid


# Toggle Mode

DEMO_MODE = True  
# ********|||||Set to False to enable real CrewAI + OpenAI execution||||||*********


app = FastAPI(title="Financial Document Analyzer")


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document")
):
    file_path = None

    try:
        os.makedirs("data", exist_ok=True)

        file_id = str(uuid.uuid4())
        file_path = f"data/{file_id}.pdf"

        with open(file_path, "wb") as f:
            f.write(await file.read())

        
        # DEMO MODE (Safe for Review)
        
        
        if DEMO_MODE:

            demo_response = f"""
Financial Document Analysis (Demo Mode)

Query: {query}

Key Financial Highlights:
- Revenue appears stable.
- Moderate operating margins.
- Manageable debt levels.

Risk Assessment:
- Market volatility risk.
- Liquidity concerns possible.
- Sector competition risk.

Investment Recommendation:
- Balanced strategy suggested.
"""

            return {
                "mode": "demo",
                "status": "success",
                "analysis": demo_response.strip(),
                "file_processed": file.filename
            }

        
        
        # REAL CREWAI EXECUTION
        
        
        else:
            from crewai import Crew, Process
            from agents import financial_analyst
            from task import analyze_financial_document

            crew = Crew(
                agents=[financial_analyst],
                tasks=[analyze_financial_document],
                process=Process.sequential,
            )

            result = crew.kickoff({
                "query": query,
                "file_path": file_path
            })

            return {
                "mode": "ai",
                "status": "success",
                "analysis": str(result),
                "file_processed": file.filename
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

    finally:
        if file_path and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass