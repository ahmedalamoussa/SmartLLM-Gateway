from config import MODELS
from services.llm_service import generate_response

prompt = "Define Docker in one sentence."

for model in MODELS:
    print(f"\nTesting: {model}")

    try:
        result = generate_response(prompt, model)

        print("Status: SUCCESS")
        print("Latency:", result["latency"], "s")
        print("Tokens:", result["total_tokens"])
        print("Cost:", result["cost"], "$")
        print("Response:", result["response"])
        print("Simulated cost:", result["simulated_cost"], "$")

    except Exception as e:
        print("Status: FAILED")
        print("Error:", type(e).__name__)