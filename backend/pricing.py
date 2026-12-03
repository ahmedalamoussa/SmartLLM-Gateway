# Simulated prices in USD per million tokens

MODEL_PRICING = {
    "baidu/ernie-5.5-flash-preview:free": (0.15, 0.60),
    "liquid/lfm-3-1.7b:free": (0.05, 0.10),
    "nvidia/nemotron-3-ultra-550b-a55b:free": (0.80, 2.50),
    "recursive/flint-v1.0:free": (0.40, 1.20),
    "nvidia/nemotron-3.5-super-vl:free": (0.50, 1.50),
    "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free": (0.10, 0.30)
}


def calculate_cost(model, input_tokens, output_tokens):

    input_price, output_price = MODEL_PRICING[model]

    return (
        input_tokens * input_price
        + output_tokens * output_price
    ) / 1_000_000