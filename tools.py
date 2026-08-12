import os
from dotenv import load_dotenv
from exa_py import Exa

load_dotenv()


class JobTools:
    def __init__(self):
        api_key = os.getenv("EXA_API_KEY")
        self.exa = Exa(api_key=api_key) if api_key else None

    def extract_job_description(self, job_description):
        """
        Returns the original job description.
        """
        return job_description

    def research_company(self, company_name):
        """
        Search company information using Exa.
        """

        if self.exa is None:
            return "EXA_API_KEY not found."

        try:
            result = self.exa.search_and_contents(
                f"{company_name} company overview",
                num_results=3
            )

            company_info = ""

            for item in result.results:
                company_info += f"Title: {item.title}\n"
                company_info += f"URL: {item.url}\n"

                if hasattr(item, "text"):
                    company_info += item.text[:700]

                company_info += "\n\n"

            return company_info

        except Exception as e:
            return f"Company research failed: {e}"