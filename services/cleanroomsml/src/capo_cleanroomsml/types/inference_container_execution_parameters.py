"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#InferenceContainerExecutionParameters``."""

from typing_extensions import NotRequired, TypedDict


class InferenceContainerExecutionParameters(TypedDict, closed=True):
    max_payload_in_mb: NotRequired["int"]
    """<p>The maximum size of the inference container payload, specified in MB. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceContainerExecutionParameters) -> dict:
    out: dict = {}
    if "max_payload_in_mb" in value:
        out["maxPayloadInMB"] = value["max_payload_in_mb"]
    return out


def _deserialize_json(data: dict) -> InferenceContainerExecutionParameters:
    out: InferenceContainerExecutionParameters = {}  # type: ignore[typeddict-item]
    if data.get("maxPayloadInMB") is not None:
        out["max_payload_in_mb"] = data["maxPayloadInMB"]
    return out
