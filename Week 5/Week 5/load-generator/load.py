import requests
import random
import time

SERVICES = {
    "auth":        "http://localhost:5000",
    "payment":     "http://localhost:5001",
    "gateway":     "http://localhost:5002",
    "transaction": "http://localhost:5003",
    "fraud":       "http://localhost:5004",
}

users = [f"user_{i}" for i in range(1, 50)]

def run_transaction():
    user = random.choice(users)
    amount = random.choice([
        random.uniform(10, 500),
        random.uniform(500, 5000),
        random.uniform(5000, 80000),
    ])

    try:
        r = requests.post(f"{SERVICES['auth']}/auth/token",
            json={"user_id": user}, timeout=2)
        if r.status_code != 200:
            return
        token = r.json().get("token")

        requests.post(f"{SERVICES['fraud']}/fraud/check", json={
            "amount": amount,
            "new_device": random.random() < 0.2,
            "foreign_ip": random.random() < 0.1,
        }, timeout=2)

        requests.post(f"{SERVICES['payment']}/payment/process",
            json={"amount": amount, "token": token}, timeout=2)

        requests.post(f"{SERVICES['gateway']}/gateway/transfer",
            json={"amount": amount, "token": token}, timeout=2)

        requests.post(f"{SERVICES['transaction']}/transaction/create",
            json={"type": random.choice(["transfer","withdrawal","deposit"]),
                  "amount": amount, "token": token}, timeout=2)

        print(f"✓ Transaction: user={user} amount=₹{amount:.0f}")

    except Exception as e:
        print(f"✗ Error: {e}")

print("Load generator started! Sending transactions...")
while True:
    run_transaction()
    time.sleep(random.uniform(0.2, 1.0))
