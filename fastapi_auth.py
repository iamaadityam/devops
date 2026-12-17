from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

# Function 1: Authentication
def verify_user():
    username = "aaditya"
    password = "1234"

    if username == "aaditya" and password == "1234":
        return username

    raise HTTPException(status_code=401, detail="Wrong credentials")


# Function 2: Protected endpoint
@app.get("/secret")
def secret(user = Depends(verify_user)):
    return {"message": f"Welcome {user}! Here is your secret."}
