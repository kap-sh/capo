"""Generated from Smithy shape ``com.amazonaws.schemas#ListSchemaVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__list_of_schema_version_summary
    import capo_schemas.types.__string


class ListSchemaVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>"""
    schema_versions: NotRequired[
        "capo_schemas.types.__list_of_schema_version_summary.__listOfSchemaVersionSummary"
    ]
    """<p>An array of schema version summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSchemaVersionsResponse:
    out: ListSchemaVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("SchemaVersions") is not None:
        import capo_schemas.types.__list_of_schema_version_summary

        out["schema_versions"] = (
            capo_schemas.types.__list_of_schema_version_summary._deserialize_json(
                data["SchemaVersions"]
            )
        )
    return out
