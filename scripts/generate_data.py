import pandas as pd
import random
import os

# Define categories and common task patterns
CATEGORIES = {
    "Work": [
        "Finish the project report", "Attend team meeting", "Update JIRA tickets", 
        "Write unit tests for API", "Review pull request", "Design database schema",
        "Prepare presentation for client", "Fix bug in login module", "Discuss roadmap with manager"
    ],
    "Personal": [
        "Buy groceries", "Call Mom", "Gym workout session", "Pay electricity bill",
        "Book dentist appointment", "Go for a run", "Read a chapter of a book",
        "Clean the living room", "Cook dinner for friends"
    ],
    "Urgent": [
        "CRITICAL: Fix production server", "ASAP: Reply to CEO's email", 
        "Emergency: Update security patches", "Deadline: Submit tax documents",
        "Immediate attention: Server down"
    ],
    "Shopping": [
        "Buy new sneakers", "Order office chair", "Get milk and eggs", 
        "Buy birthday gift for Sarah", "Order groceries online", "Get cleaning supplies"
    ]
}

def generate_synthetic_data(num_samples=1000):
    data = []
    for _ in range(num_samples):
        category = random.choice(list(CATEGORIES.keys()))
        base_title = random.choice(CATEGORIES[category])
        
        # Add some variety to the titles
        suffixes = ["", " today", " by EOD", " tomorrow", " soon", "!"]
        title = base_title + random.choice(suffixes)
        
        # Phase 4: Predict time estimation (Minutes)
        # Simple logic: Work tasks take longer, Shopping/Personal shorter
        if category == "Work":
            estimated_minutes = random.randint(30, 240)
        elif category == "Urgent":
            estimated_minutes = random.randint(15, 60)
        else:
            estimated_minutes = random.randint(5, 45)

        data.append({
            "title": title, 
            "category": category,
            "estimated_minutes": estimated_minutes
        })
    
    df = pd.DataFrame(data)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/training_data.csv", index=False)
    print(f"✅ Generated {num_samples} samples and saved to data/training_data.csv")

if __name__ == "__main__":
    generate_synthetic_data(1000)
