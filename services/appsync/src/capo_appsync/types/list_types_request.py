"""Generated from Smithy shape ``com.amazonaws.appsync#ListTypesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.max_results
    import capo_appsync.types.pagination_token
    import capo_appsync.types.string
    import capo_appsync.types.type_definition_format


class ListTypesRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The API ID.</p>"""
    format: "capo_appsync.types.type_definition_format.TypeDefinitionFormat"
    """<p>The type format: SDL or JSON.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""
    max_results: NotRequired["capo_appsync.types.max_results.MaxResults"]
    """<p>The maximum number of results that you want the request to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTypesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTypesRequest:
    out: ListTypesRequest = {}  # type: ignore[typeddict-item]
    if data.get("apiId") is not None:
        out["api_id"] = data["apiId"]
    else:
        out["api_id"] = ""
    if data.get("format") is not None:
        import capo_appsync.types.type_definition_format

        out["format"] = capo_appsync.types.type_definition_format.deserialize_json(
            data["format"]
        )
    else:
        import typing

        out["format"] = typing.cast(
            "capo_appsync.types.type_definition_format.TypeDefinitionFormat", ""
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
