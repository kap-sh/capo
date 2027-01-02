"""Generated from Smithy shape ``com.amazonaws.glue#ListSchemaVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_registry_token_string
    import capo_glue.types.schema_version_list


class ListSchemaVersionsResponse(TypedDict, closed=True):
    schemas: NotRequired["capo_glue.types.schema_version_list.SchemaVersionList"]
    """<p>An array of <code>SchemaVersionList</code> objects containing details of each schema version.</p>"""
    next_token: NotRequired[
        "capo_glue.types.schema_registry_token_string.SchemaRegistryTokenString"
    ]
    """<p>A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSchemaVersionsResponse:
    out: ListSchemaVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Schemas") is not None:
        import capo_glue.types.schema_version_list

        out["schemas"] = capo_glue.types.schema_version_list._deserialize_aws_json_1_1(
            data["Schemas"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
