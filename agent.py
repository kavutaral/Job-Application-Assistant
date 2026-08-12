from tools import JobTools


class JDExtractor:

    def __init__(self):
        self.tools = JobTools()

    def extract(self, job_description):
        return self.tools.extract_job_description(job_description)


class CompanyResearcher:

    def __init__(self):
        self.tools = JobTools()

    def research(self, company_name):
        return self.tools.research_company(company_name)


class CoverLetterWriter:

    def generate_cover_letter(
        self,
        candidate_name,
        company_name,
        job_title,
        job_description,
        company_research=""
    ):

        letter = f"""
Dear Hiring Manager,

I am excited to apply for the {job_title} position at {company_name}.

After reviewing the job description, I believe my skills and enthusiasm make me a strong candidate for this role.

My qualifications closely match the requirements mentioned in the job description.

Company Research
----------------
{company_research}

Why Me?
--------
• Strong communication skills

• Problem-solving ability

• Team player

• Quick learner

• Passionate about delivering quality work

I would welcome the opportunity to contribute to {company_name} and grow as a professional.

Thank you for considering my application.

Sincerely,

{candidate_name}
"""

        return letter