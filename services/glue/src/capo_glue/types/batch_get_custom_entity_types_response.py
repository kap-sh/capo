"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetCustomEntityTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.custom_entity_type_names
    import capo_glue.types.custom_entity_types


class BatchGetCustomEntityTypesResponse(TypedDict, closed=True):
    custom_entity_types: NotRequired[
        "capo_glue.types.custom_entity_types.CustomEntityTypes"
    ]
    """<p>A list of <code>CustomEntityType</code> objects representing the custom patterns that have been created.</p>"""
    custom_entity_types_not_found: NotRequired[
        "capo_glue.types.custom_entity_type_names.CustomEntityTypeNames"
    ]
    """<p>A list of the names of custom patterns that were not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetCustomEntityTypesResponse:
    out: BatchGetCustomEntityTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomEntityTypes") is not None:
        import capo_glue.types.custom_entity_types

        out["custom_entity_types"] = (
            capo_glue.types.custom_entity_types._deserialize_aws_json_1_1(
                data["CustomEntityTypes"]
            )
        )
    if data.get("CustomEntityTypesNotFound") is not None:
        import capo_glue.types.custom_entity_type_names

        out["custom_entity_types_not_found"] = (
            capo_glue.types.custom_entity_type_names._deserialize_aws_json_1_1(
                data["CustomEntityTypesNotFound"]
            )
        )
    return out
