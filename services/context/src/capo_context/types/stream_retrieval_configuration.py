"""Generated from Smithy shape ``com.amazonaws.context#StreamRetrievalConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class StreamRetrievalConfiguration(TypedDict, closed=True):
    max_iterations: NotRequired["int"]
    """<p>The maximum number of agent turns, from 2 to 50. One turn is roughly one round of tool calls and their results. If you omit it, AWS Context uses 30. The minimum is 2, because the agent needs at least one planning turn and one acting turn.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StreamRetrievalConfiguration) -> dict:
    out: dict = {}
    if "max_iterations" in value:
        out["maxIterations"] = value["max_iterations"]
    return out


def deserialize_cbor(data: dict) -> StreamRetrievalConfiguration:
    out: StreamRetrievalConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("maxIterations") is not None:
        out["max_iterations"] = data["maxIterations"]
    return out
