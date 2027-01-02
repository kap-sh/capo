"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMetadataFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_metadata_filter_type
    import capo_sagemaker.types.string256


class ModelMetadataFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.model_metadata_filter_type.ModelMetadataFilterType"
    ]
    """<p>The name of the of the model to filter by.</p>"""
    value: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The value to filter the model metadata.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMetadataFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_sagemaker.types.model_metadata_filter_type

        out["Name"] = (
            capo_sagemaker.types.model_metadata_filter_type._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out
