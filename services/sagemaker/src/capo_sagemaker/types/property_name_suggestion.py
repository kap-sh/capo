"""Generated from Smithy shape ``com.amazonaws.sagemaker#PropertyNameSuggestion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_property_name


class PropertyNameSuggestion(TypedDict, closed=True):
    property_name: NotRequired[
        "capo_sagemaker.types.resource_property_name.ResourcePropertyName"
    ]
    """<p>A suggested property name based on what you entered in the search textbox in the SageMaker console.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PropertyNameSuggestion:
    out: PropertyNameSuggestion = {}  # type: ignore[typeddict-item]
    if data.get("PropertyName") is not None:
        out["property_name"] = data["PropertyName"]
    return out
