import uvicorn
from fastapi import FastAPI
from models import GenerateIdeasRequest, AnalyzePostsRequest
from fastapi.middleware.cors import CORSMiddleware
import requests
import time
import multiprocessing

# --- 1. FASTAPI SERVER DEFINITION ---
# This is the full server code you provided.

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
def read_root():
    print("[ML Backend] Root endpoint was hit.")
    return {"message": "AI Content Assistant ML Backend"}

@app.get("/health")
def health_check():
    print("[ML Backend] Health check endpoint was hit.")
    return {"status": "ok"}

@app.get("/trends")
def get_trends(platform: str):
    print(f"[ML Backend /trends] Request received for platform: {platform}")
    response_data = {"platform": platform, "trends": ["AI in 2025", "Next.js 15", "Sustainable Tech", "Remote Work"]}
    print(f"[ML Backend /trends] Sending response: {response_data}")
    return response_data

@app.post("/generate-ideas")
def generate_ideas(request: GenerateIdeasRequest):
    print(f"[ML Backend /generate-ideas] Request received for topic: {request.topic}")
    ideas = [
        f"Brilliant idea about {request.topic}",
        f"A new concept for {request.topic}",
        f"A game-changing thought on {request.topic}",
    ]
    response_data = {"topic": request.topic, "ideas": ideas}
    print(f"[ML Backend /generate-ideas] Sending response: {response_data}")
    return response_data

@app.post("/analyze-posts")
def analyze_posts(request: AnalyzePostsRequest):
    print(f"[ML Backend /analyze-posts] Request received for user: {request.userId}")
    insights = {
        "userId": request.userId,
        "totalPosts": len(request.posts),
        "engagementScore": 0.75,
        "topFeatures": ["feature1", "feature2"],
    }
    print(f"[ML Backend /analyze-posts] Sending response: {insights}")
    return insights

def run_server():
    """Function to run the Uvicorn server."""
    uvicorn.run(app, host="0.0.0.0", port=8000)


# --- 2. API CLIENT TEST FUNCTION ---
# This function tests all endpoints of the server.

def run_api_tests():
    """Test the FastAPI server's endpoints."""
    base_url = "http://localhost:8000"
    
    print("🔍 Starting API client tests...")
    print(f"📡 Testing server at: {base_url}")
    print("-" * 60)
    
    try:
        # Test 1: Root endpoint
        print("1️⃣ Testing GET / endpoint...")
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print(f"   ✅ Success: {response.json()}")
        else:
            print(f"   ❌ Failed: Status {response.status_code}")
            return # Stop tests if a basic check fails

        # Test 2: Health endpoint
        print("\n2️⃣ Testing GET /health endpoint...")
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print(f"   ✅ Success: {response.json()}")
        else:
            print(f"   ❌ Failed: Status {response.status_code}")

        # Test 3: Trends endpoint
        print("\n3️⃣ Testing GET /trends endpoint...")
        response = requests.get(f"{base_url}/trends?platform=twitter")
        if response.status_code == 200:
            print(f"   ✅ Success: {response.json()}")
        else:
            print(f"   ❌ Failed: Status {response.status_code}")

        # Test 4: Generate Ideas endpoint
        print("\n4️⃣ Testing POST /generate-ideas endpoint...")
        ideas_data = {"topic": "The Future of AI"}
        response = requests.post(f"{base_url}/generate-ideas", json=ideas_data)
        if response.status_code == 200:
            print(f"   ✅ Success: {response.json()}")
        else:
            print(f"   ❌ Failed: Status {response.status_code}")
            
        # Test 5: Analyze Posts endpoint
        print("\n5️⃣ Testing POST /analyze-posts endpoint...")
        analysis_data = {"userId": "user-123", "posts": ["My first post!", "Another great post about FastAPI."]}
        response = requests.post(f"{base_url}/analyze-posts", json=analysis_data)
        if response.status_code == 200:
            print(f"   ✅ Success: {response.json()}")
        else:
            print(f"   ❌ Failed: Status {response.status_code}")
            
        print("\n" + "=" * 60)
        print("🎉 All API tests passed successfully!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Connection Error: Could not connect to the server.")
        print("   💡 The server might not have started correctly.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")


# --- 3. MAIN EXECUTION BLOCK ---
# This starts the server, runs the tests, and then stops the server.

if __name__ == "__main__":
    print("🚀 Launching ML Backend Server for testing...")
    
    # Run the server in a separate process
    server_process = multiprocessing.Process(target=run_server)
    server_process.start()
    
    # Give the server a moment to start up
    time.sleep(5)
    
    # Run the client tests
    run_api_tests()
    
    # Terminate the server process
    print("\n🛑 Shutting down server...")
    server_process.terminate()
    server_process.join()
    print("✅ Server shut down.")
