"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ListSchemasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_identifier
    import capo_cleanrooms.types.max_results
    import capo_cleanrooms.types.pagination_token
    import capo_cleanrooms.types.schema_type


class ListSchemasInput(TypedDict, closed=True):
    collaboration_identifier: (
        "capo_cleanrooms.types.collaboration_identifier.CollaborationIdentifier"
    )
    """<p>A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID.</p>"""
    schema_type: NotRequired["capo_cleanrooms.types.schema_type.SchemaType"]
    """<p>If present, filter schemas by schema type.</p>"""
    next_token: NotRequired["capo_cleanrooms.types.pagination_token.PaginationToken"]
    """<p>The pagination token that's used to fetch the next set of results.</p>"""
    max_results: NotRequired["capo_cleanrooms.types.max_results.MaxResults"]
    """<p>The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSchemasInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSchemasInput:
    out: ListSchemasInput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationIdentifier") is not None:
        out["collaboration_identifier"] = data["collaborationIdentifier"]
    else:
        out["collaboration_identifier"] = ""
    if data.get("schemaType") is not None:
        import capo_cleanrooms.types.schema_type

        out["schema_type"] = capo_cleanrooms.types.schema_type.deserialize_json(
            data["schemaType"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
