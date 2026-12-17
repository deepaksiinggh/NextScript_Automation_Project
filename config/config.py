from pathlib import Path
from dotenv import dotenv_values


BASE_DIR = Path(__file__).resolve().parent.parent


class Config:

    def __init__(self, environment):

        self.ENVIRONMENT = environment

        env_file = BASE_DIR / f".env.{environment}"

        if not env_file.is_file():
            raise FileNotFoundError(f"Environment file not found: {env_file}")

        data = dotenv_values(env_file)

        self.ADMIN_BASE_URL = data.get("ADMIN_BASE_URL")
        self.ADMIN_EMAIL = data.get("ADMIN_EMAIL")
        self.ADMIN_PASSWORD = data.get("ADMIN_PASSWORD")

        self.TUTOR_BASE_URL = data.get("TUTOR_BASE_URL")
        self.TUTOR_EMAIL = data.get("TUTOR_EMAIL")
        self.TUTOR_PASSWORD = data.get("TUTOR_PASSWORD")

        self.STUDENT_BASE_URL = data.get("STUDENT_BASE_URL")
        self.STUDENT_EMAIL = data.get("STUDENT_EMAIL")
        self.STUDENT_PASSWORD = data.get("STUDENT_PASSWORD")

        self.PARENT_BASE_URL = data.get("PARENT_BASE_URL")
        self.PARENT_EMAIL = data.get("PARENT_EMAIL")
        self.PARENT_PASSWORD = data.get("PARENT_PASSWORD")

    @staticmethod
    def validate_url(url, panel):
        if not url or not url.strip():
            raise ValueError(f"{panel} BASE_URL is not configured")