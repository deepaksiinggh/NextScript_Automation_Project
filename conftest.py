import pytest
from config.config import Config


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="staging",
        choices=["staging", "production"],
        help="Select the execution environment"
    )


@pytest.fixture(scope="session")
def environment(request):
    return request.config.getoption("--env")


@pytest.fixture(scope="session")
def app_config(environment):
    return Config(environment)


@pytest.fixture(scope="session")
def student_base_url(app_config):
    app_config.validate_url(
        app_config.STUDENT_BASE_URL, "Student"
    )
    return app_config.STUDENT_BASE_URL


@pytest.fixture(scope="session")
def environment(request):
    selected_env = request.config.getoption("--env")

    if selected_env == "production":
        raise pytest.UsageError(
            "Production automation is currently disabled."
        )

    return selected_env