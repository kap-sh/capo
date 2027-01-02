"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeMetadataModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.metadata_model_reference_list
    import capo_database_migration_service.types.string


class DescribeMetadataModelResponse(TypedDict, closed=True):
    metadata_model_name: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The name of the metadata model.</p>"""
    metadata_model_type: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The type of the metadata model.</p>"""
    target_metadata_models: NotRequired[
        "capo_database_migration_service.types.metadata_model_reference_list.MetadataModelReferenceList"
    ]
    """<p>A list of counterpart metadata models in the target. This field is populated only when Origin is SOURCE and after the object has been converted by DMS Schema Conversion.</p>"""
    definition: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The SQL text of the metadata model. This field might not be populated for some metadata models.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMetadataModelResponse:
    out: DescribeMetadataModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetadataModelName") is not None:
        out["metadata_model_name"] = data["MetadataModelName"]
    if data.get("MetadataModelType") is not None:
        out["metadata_model_type"] = data["MetadataModelType"]
    if data.get("TargetMetadataModels") is not None:
        import capo_database_migration_service.types.metadata_model_reference_list

        out["target_metadata_models"] = (
            capo_database_migration_service.types.metadata_model_reference_list._deserialize_aws_json_1_1(
                data["TargetMetadataModels"]
            )
        )
    if data.get("Definition") is not None:
        out["definition"] = data["Definition"]
    return out
