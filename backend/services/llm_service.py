from litellm import completion
from dotenv import load_dotenv
import time
from pricing import calculate_cost

load_dotenv()


def generate_response(prompt, model):

    start = time.perf_counter()
    response = completion(
    model=f"openrouter/{model}",
    messages=[
        {"role": "user", "content": prompt}
    ],
    timeout=15,
    num_retries=0,
    max_tokens=256
)



    latency = time.perf_counter() - start
    content = response.choices[0].message.content

    if not content or not content.strip():
        raise ValueError("Empty LLM response")

    return {
        "model": response.model,
        "response": content,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
        "total_tokens": response.usage.total_tokens,
        "cost": getattr(response.usage, "cost", None),
        "latency": round(latency, 3),
        "simulated_cost": calculate_cost(
            model,
            response.usage.prompt_tokens,
            response.usage.completion_tokens
        ),
    }