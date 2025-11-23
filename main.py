from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import json
import csv
import math

app = FastAPI(title="Aegis Enterprise", version="3.0")

HR_DB = "employees.json"
SALES_DB = "sales_legacy.csv"

def create_salary_range(amount):
    lower = math.floor(amount / 10000) * 10
    return f"${lower}k - ${lower + 10}k"

class AnonymizeRequest(BaseModel):
    email: str

# --- 1. THE NEW DASHBOARD (Frontend) ---
@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FutureCorp HR Admin</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { background-color: #f8f9fa; padding: 20px; }
            .redacted { background-color: #ffe6e6; color: #d63384; font-weight: bold; }
            .card { margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
            .live-badge { animation: pulse 2s infinite; }
            @keyframes pulse { 0% { opacity: 1; } 50% { opacity: 0.5; } 100% { opacity: 1; } }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <h1>🛡️ FutureCorp <span class="text-primary">Data Compliance Portal</span></h1>
                <span class="badge bg-success live-badge">● System Live</span>
            </div>
            
            <div class="card">
                <div class="card-header bg-dark text-white">Employee Database (Real-Time)</div>
                <div class="card-body">
                    <table class="table table-hover">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Email</th>
                                <th>NID</th>
                                <th>Address</th>
                                <th>Salary</th>
                            </tr>
                        </thead>
                        <tbody id="table-body"></tbody>
                    </table>
                </div>
            </div>
        </div>

        <script>
            async function fetchData() {
                const response = await fetch('/employees_data');
                const data = await response.json();
                const tbody = document.getElementById('table-body');
                tbody.innerHTML = '';
                
                data.forEach(emp => {
                    let rowClass = emp.is_anonymized ? "redacted" : "";
                    let row = `
                        <tr class="${rowClass}">
                            <td>${emp.id}</td>
                            <td>${emp.name}</td>
                            <td>${emp.email}</td>
                            <td>${emp.nid || 'N/A'}</td>
                            <td>${emp.address || 'N/A'}</td>
                            <td>${emp.salary}</td>
                        </tr>
                    `;
                    tbody.innerHTML += row;
                });
            }
            // Auto-refresh every 2 seconds
            setInterval(fetchData, 2000);
            fetchData();
        </script>
    </body>
    </html>
    """

# --- 2. API ENDPOINTS ---
@app.get("/employees_data")
def get_raw_data():
    """Internal API for the dashboard"""
    with open(HR_DB, "r") as f:
        return json.load(f)

# Keep this for Watsonx (so it can 'see' the list if asked)
@app.get("/employees")
def get_employees_for_watson():
    with open(HR_DB, "r") as f:
        return json.load(f)

@app.post("/anonymize_employee")
def enterprise_wipe(request: AnonymizeRequest):
    target_email = request.email.lower().strip()
    
    # 1. Update JSON (HR)
    with open(HR_DB, "r") as f:
        hr_data = json.load(f)
    
    found = False
    for emp in hr_data:
        if emp["email"] == target_email:
            emp["name"] = "REDACTED"
            emp["email"] = f"deleted_{emp['id']}@futurecorp.com"
            emp["nid"] = "████-██-████"
            emp["address"] = "REDACTED LOCATION"
            emp["salary"] = create_salary_range(emp["salary"])
            emp["is_anonymized"] = True
            found = True

    if found:
        with open(HR_DB, "w") as f:
            json.dump(hr_data, f, indent=4)

    # 2. Update CSV (Legacy)
    rows = []
    with open(SALES_DB, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)
        for row in reader:
            if row[1] == target_email:
                row[1] = "REDACTED" # Email
                row[2] = "REDACTED" # Name
                row[4] = "GDPR_PURGED" # Status
            rows.append(row)
            
    with open(SALES_DB, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    return {"status": "success", "message": "GDPR Scrub Complete across all systems."}