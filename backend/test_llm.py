from services.llm_service import generate_response
import json

result = generate_response(
    prompt="Explain Kubernetes briefly.",
    model="nvidia/nemotron-3.5-lightning:free"
)

print(json.dumps(result, indent=4))