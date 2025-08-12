from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from starlette.status import HTTP_401_UNAUTHORIZED
import secrets
import subprocess
import os # For environment variables

app = FastAPI()
security = HTTPBasic()

# --- Security Enhancement: Load credentials from environment variables ---
# In a real-world scenario, avoid hardcoding credentials.
# Set these environment variables before running your application:
# export VM_USERNAME="your_secure_username"
# export VM_PASSWORD="your_secure_password"

# For demonstration, if environment variables are not set, it will fallback to a default.
# NEVER use these defaults in production.
VM_USERNAME = os.getenv("VM_USERNAME", "eliaquim.monteiro")
VM_PASSWORD = os.getenv("VM_PASSWORD", "4<&0NE<3v<A#")


def verify_credentials(credentials: HTTPBasicCredentials):
    # Use secrets.compare_digest for secure comparison against timing attacks
    correct_username = secrets.compare_digest(credentials.username, VM_USERNAME)
    correct_password = secrets.compare_digest(credentials.password, VM_PASSWORD)

    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas",
            headers={"WWW-Authenticate": "Basic"},
        )

@app.get("/executar-comando")
async def executar_comando(credentials: HTTPBasicCredentials = Depends(security)):
    verify_credentials(credentials)

    # --- Security Note: Be extremely cautious when executing commands from user input ---
    # This example directly runs 'ls -l'. If you were to allow users to provide
    # the command, you would need robust sanitization and validation to prevent
    # command injection vulnerabilities. Never directly pass user input to subprocess.run
    # without proper security measures.

    try:
        # Example: Execute 'ls -l' on the VM
        # For security, avoid running arbitrary commands from client input.
        # This example is hardcoded for demonstration.
        result = subprocess.run(["ls", "-l"], capture_output=True, text=True, check=True)
        return {"output": result.stdout}
    except subprocess.CalledProcessError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao executar comando: {e.stderr.strip()}"
        )
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Comando não encontrado. Certifique-se de que está disponível no PATH."
        )



#API PARA TESTAR PORTAS
