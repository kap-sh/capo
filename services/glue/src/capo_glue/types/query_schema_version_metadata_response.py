"""Generated from Smithy shape ``com.amazonaws.glue#QuerySchemaVersionMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.metadata_info_map
    import capo_glue.types.schema_registry_token_string
    import capo_glue.types.schema_version_id_string


class QuerySchemaVersionMetadataResponse(TypedDict, closed=True):
    metadata_info_map: NotRequired["capo_glue.types.metadata_info_map.MetadataInfoMap"]
    """<p>A map of a metadata key and associated values.</p>"""
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The unique version ID of the schema version.</p>"""
    next_token: NotRequired[
        "capo_glue.types.schema_registry_token_string.SchemaRegistryTokenString"
    ]
    """<p>A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QuerySchemaVersionMetadataResponse:
    out: QuerySchemaVersionMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetadataInfoMap") is not None:
        import capo_glue.types.metadata_info_map

        out["metadata_info_map"] = (
            capo_glue.types.metadata_info_map._deserialize_aws_json_1_1(
                data["MetadataInfoMap"]
            )
        )
    if data.get("SchemaVersionId") is not None:
        out["schema_version_id"] = data["SchemaVersionId"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
