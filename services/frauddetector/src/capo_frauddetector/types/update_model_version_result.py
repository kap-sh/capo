"""Generated from Smithy shape ``com.amazonaws.frauddetector#UpdateModelVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.float_version_string
    import capo_frauddetector.types.model_identifier
    import capo_frauddetector.types.model_type_enum
    import capo_frauddetector.types.string


class UpdateModelVersionResult(TypedDict, closed=True):
    model_id: NotRequired["capo_frauddetector.types.model_identifier.modelIdentifier"]
    """<p>The model ID.</p>"""
    model_type: NotRequired["capo_frauddetector.types.model_type_enum.ModelTypeEnum"]
    """<p>The model type.</p>"""
    model_version_number: NotRequired[
        "capo_frauddetector.types.float_version_string.floatVersionString"
    ]
    """<p>The model version number of the model version updated.</p>"""
    status: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The status of the updated model version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateModelVersionResult:
    out: UpdateModelVersionResult = {}  # type: ignore[typeddict-item]
    if data.get("modelId") is not None:
        out["model_id"] = data["modelId"]
    if data.get("modelType") is not None:
        import capo_frauddetector.types.model_type_enum

        out["model_type"] = (
            capo_frauddetector.types.model_type_enum._deserialize_aws_json_1_1(
                data["modelType"]
            )
        )
    if data.get("modelVersionNumber") is not None:
        out["model_version_number"] = data["modelVersionNumber"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
