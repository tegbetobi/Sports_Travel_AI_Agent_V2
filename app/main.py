import sys
import subprocess  #subprocess allows Python to start other programs or commands.
import time
import requests
from dotenv import load_dotenv
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)
load_dotenv()

BACKEND_URL = "http://127.0.0.1:8000/docs"

def wait_for_backend(timeout=60):
    logger.info("Waiting for backend to be ready...")
    start = time.time()

    while time.time() - start < timeout:
        try:
            r = requests.get(BACKEND_URL) #used to send HTTP request to backend and check if backend is reachable and running 
            if r.status_code == 200: #if https status code is successful
                logger.info("Backend is ready")
                return
        except Exception:
            pass
        time.sleep(1)

    raise RuntimeError("Backend did not start in time")

def run_backend():
    logger.info("Starting backend service...")
    subprocess.Popen(
        [
            sys.executable, "-m", "uvicorn",
            "app.backend.api:app",
            "--host", "127.0.0.1",
            "--port", "8000",
        ]
    )
    '''
    Popen starts the command but does not wait for it to finish.
    That is important because your backend is a long-running server. If Python waited for it to finish, the frontend would never start.
    This is useful because both the backend and frontend are long-running services, and the script needs to start them separately.

    This tells uvicorn where the FastAPI is
    File/module: app.backend.api
    FastAPI object: app
'''

def run_frontend():
    logger.info("Starting frontend service...")
    subprocess.Popen(
        [
            sys.executable, "-m", "streamlit",
            "run", "app/frontend/ui.py",
        ]
    )

    '''
sys.executable gives the path to the current Python interpreter.
This is useful because it makes sure uvicorn and streamlit run using the same Python environment as your project
'''
if __name__ == "__main__": 
    #main execution block. It ensures the startup code runs only when the file is executed directly
    # if the file is imported by another module, it does not automatically start the server
    try:
        run_backend()
        wait_for_backend()
        run_frontend()
    except Exception as e:
        logger.error("Application startup failed")
        raise CustomException("Failed to start application", e)


    
'''
This file acts like the application launcher. 
It starts your backend FastAPI service, waits until the backend is ready, and then starts your Streamlit frontend.

'''