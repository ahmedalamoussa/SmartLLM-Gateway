from config import MODELS
from threading import Lock
import time

lock = Lock()
index = 0
COOLDOWN = 60

model_stats = {
    model: {
        "requests": 0,
        "failures": 0,
        "total_latency": 0.0,
        "cooldown_until": 0
    }
    for model in MODELS
}


def update_stats(model, latency):
    with lock:
        model_stats[model]["requests"] += 1
        model_stats[model]["total_latency"] += latency
        model_stats[model]["cooldown_until"] = 0


def record_failure(model):
    with lock:
        model_stats[model]["failures"] += 1
        model_stats[model]["cooldown_until"] = (
            time.monotonic() + COOLDOWN
        )


def average_latency(model):
    stats = model_stats[model]

    if stats["requests"] == 0:
        return None

    return stats["total_latency"] / stats["requests"]


def select_model(strategy="round_robin"):
    global index

    with lock:
        available = [
            model for model in MODELS
            if model_stats[model]["cooldown_until"]
            <= time.monotonic()
        ]

        if not available:
            raise RuntimeError("No available models")

        if strategy == "latency":

            for model in available:
                if model_stats[model]["requests"] == 0:
                    return model

            return min(available, key=average_latency)

        model = available[index % len(available)]
        index += 1

        return model


def get_stats():
    with lock:
        return {
            model: {
                "requests": model_stats[model]["requests"],
                "failures": model_stats[model]["failures"],
                "average_latency": average_latency(model),
                "available": (
                    model_stats[model]["cooldown_until"]
                    <= time.monotonic()
                )
            }
            for model in MODELS
        }