## Frontend

## Backend

### Environment Setup

```
python -m venv myenv
<!-- run the below code in powershell -->
& D:/fastapi-demo-products-with-ui/myenv/Scripts/Activate.ps1  
pip install fastapi uvicorn
pip install sqlalchemy psycopg2

```
To run the the backend server

```
python -m venv myenv
uvicorn main:app --reload

```