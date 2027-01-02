"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMetadataSearchExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_metadata_filters


class ModelMetadataSearchExpression(TypedDict, closed=True):
    filters: NotRequired[
        "capo_sagemaker.types.model_metadata_filters.ModelMetadataFilters"
    ]
    """<p>A list of filter objects.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMetadataSearchExpression) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_sagemaker.types.model_metadata_filters

        out["Filters"] = (
            capo_sagemaker.types.model_metadata_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    return out
