"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InferenceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.maximum_length
    import capo_bedrock_agent_runtime.types.stop_sequences
    import capo_bedrock_agent_runtime.types.temperature
    import capo_bedrock_agent_runtime.types.top_k
    import capo_bedrock_agent_runtime.types.top_p


class InferenceConfiguration(TypedDict, closed=True):
    temperature: NotRequired["capo_bedrock_agent_runtime.types.temperature.Temperature"]
    """<p>The likelihood of the model selecting higher-probability options while generating a response. A lower value makes the model more likely to choose higher-probability options, while a higher value makes the model more likely to choose lower-probability options.</p>"""
    top_p: NotRequired["capo_bedrock_agent_runtime.types.top_p.TopP"]
    """<p>While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for <code>Top P</code> determines the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set <code>topP</code> to 0.8, the model only selects the next token from the top 80% of the probability distribution of next tokens.</p>"""
    top_k: NotRequired["capo_bedrock_agent_runtime.types.top_k.TopK"]
    """<p>While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for <code>topK</code> is the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set <code>topK</code> to 50, the model selects the next token from among the top 50 most likely choices.</p>"""
    maximum_length: NotRequired[
        "capo_bedrock_agent_runtime.types.maximum_length.MaximumLength"
    ]
    """<p>The maximum number of tokens allowed in the generated response.</p>"""
    stop_sequences: NotRequired[
        "capo_bedrock_agent_runtime.types.stop_sequences.StopSequences"
    ]
    """<p>A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating the response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceConfiguration) -> dict:
    out: dict = {}
    if "temperature" in value:
        out["temperature"] = (
            "NaN"
            if value["temperature"] != value["temperature"]
            else "Infinity"
            if value["temperature"] == float("inf")
            else "-Infinity"
            if value["temperature"] == float("-inf")
            else value["temperature"]
        )
    if "top_p" in value:
        out["topP"] = (
            "NaN"
            if value["top_p"] != value["top_p"]
            else "Infinity"
            if value["top_p"] == float("inf")
            else "-Infinity"
            if value["top_p"] == float("-inf")
            else value["top_p"]
        )
    if "top_k" in value:
        out["topK"] = value["top_k"]
    if "maximum_length" in value:
        out["maximumLength"] = value["maximum_length"]
    if "stop_sequences" in value:
        import capo_bedrock_agent_runtime.types.stop_sequences

        out["stopSequences"] = (
            capo_bedrock_agent_runtime.types.stop_sequences._serialize_json(
                value["stop_sequences"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InferenceConfiguration:
    out: InferenceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("temperature") is not None:
        out["temperature"] = float(data["temperature"])
    if data.get("topP") is not None:
        out["top_p"] = float(data["topP"])
    if data.get("topK") is not None:
        out["top_k"] = data["topK"]
    if data.get("maximumLength") is not None:
        out["maximum_length"] = data["maximumLength"]
    if data.get("stopSequences") is not None:
        import capo_bedrock_agent_runtime.types.stop_sequences

        out["stop_sequences"] = (
            capo_bedrock_agent_runtime.types.stop_sequences._deserialize_json(
                data["stopSequences"]
            )
        )
    return out
