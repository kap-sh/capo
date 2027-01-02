"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeMetadataModelChildrenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.metadata_model_reference_list
    import capo_database_migration_service.types.string


class DescribeMetadataModelChildrenResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Specifies the unique pagination token that makes it possible to display the next page of metadata model children. If a marker is returned, there are more metadata model children available.</p>"""
    metadata_model_children: NotRequired[
        "capo_database_migration_service.types.metadata_model_reference_list.MetadataModelReferenceList"
    ]
    """<p>A list of child metadata models.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMetadataModelChildrenResponse:
    out: DescribeMetadataModelChildrenResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("MetadataModelChildren") is not None:
        import capo_database_migration_service.types.metadata_model_reference_list

        out["metadata_model_children"] = (
            capo_database_migration_service.types.metadata_model_reference_list._deserialize_aws_json_1_1(
                data["MetadataModelChildren"]
            )
        )
    return out
