"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteInferenceProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.inference_profile_identifier


class DeleteInferenceProfileRequest(TypedDict, closed=True):
    inference_profile_identifier: (
        "capo_bedrock.types.inference_profile_identifier.InferenceProfileIdentifier"
    )
    """<p>The Amazon Resource Name (ARN) or ID of the application inference profile to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteInferenceProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteInferenceProfileRequest:
    out: DeleteInferenceProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("inferenceProfileIdentifier") is not None:
        out["inference_profile_identifier"] = data["inferenceProfileIdentifier"]
    else:
        out["inference_profile_identifier"] = ""
    return out
