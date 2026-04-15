# Simple demo application
import os

# This is a fake secret to test if the pipeline can detect it
API_KEY = "ghp_FakeSecretTokenForDemo123456789"

def greet(name):
    return f"Hello, {name}! This is a secure DevOps demo."

if __name__ == "__main__":
    print(greet("Evaluator"))