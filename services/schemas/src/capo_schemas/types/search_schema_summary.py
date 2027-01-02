"""Generated from Smithy shape ``com.amazonaws.schemas#SearchSchemaSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__list_of_search_schema_version_summary
    import capo_schemas.types.__string


class SearchSchemaSummary(TypedDict, closed=True):
    registry_name: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The name of the registry.</p>"""
    schema_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the schema.</p>"""
    schema_name: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The name of the schema.</p>"""
    schema_versions: NotRequired[
        "capo_schemas.types.__list_of_search_schema_version_summary.__listOfSearchSchemaVersionSummary"
    ]
    """<p>An array of schema version summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchSchemaSummary:
    out: SearchSchemaSummary = {}  # type: ignore[typeddict-item]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaVersions") is not None:
        import capo_schemas.types.__list_of_search_schema_version_summary

        out["schema_versions"] = (
            capo_schemas.types.__list_of_search_schema_version_summary._deserialize_json(
                data["SchemaVersions"]
            )
        )
    return out
