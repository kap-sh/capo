"""Generated from Smithy shape ``com.amazonaws.bedrock#InferenceProfileModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.foundation_model_arn


class InferenceProfileModel(TypedDict, closed=True):
    model_arn: NotRequired["capo_bedrock.types.foundation_model_arn.FoundationModelArn"]
    """<p>The Amazon Resource Name (ARN) of the model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InferenceProfileModel:
    out: InferenceProfileModel = {}  # type: ignore[typeddict-item]
    if data.get("modelArn") is not None:
        out["model_arn"] = data["modelArn"]
    return out
