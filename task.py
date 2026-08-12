import os
from agent import CoverLetterWriter

class JobApplicationTask:

    def __init__(self):
        self.writer = CoverLetterWriter()

    def run(self, company, job_title, candidate, job_description):

        result = self.writer.generate_cover_letter(
            candidate,
            company,
            job_title,
            job_description
        )

        os.makedirs("task_outputs", exist_ok=True)

        with open("task_outputs/cover_letter.md", "w", encoding="utf-8") as f:
            f.write(result)

        with open("task_outputs/cover_letter.md", "r", encoding="utf-8") as f:
            return f.read()