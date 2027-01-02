"""Generated from Smithy shape ``com.amazonaws.bedrock#GetFoundationModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.foundation_model_details


class GetFoundationModelResponse(TypedDict, closed=True):
    model_details: NotRequired[
        "capo_bedrock.types.foundation_model_details.FoundationModelDetails"
    ]
    """<p>Information about the foundation model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFoundationModelResponse:
    out: GetFoundationModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("modelDetails") is not None:
        import capo_bedrock.types.foundation_model_details

        out["model_details"] = (
            capo_bedrock.types.foundation_model_details._deserialize_json(
                data["modelDetails"]
            )
        )
    return out
