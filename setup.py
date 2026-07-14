from setuptools import setup, find_packages

setup(
    name="api-gateway-python",
    version="1.0.0",
    packages=find_packages(),
    install_requires=["fastapi", "httpx"],
    author="Developer",
    description="Fast API gateway with rate limiting and auth",
    python_requires=">=3.8",
)
