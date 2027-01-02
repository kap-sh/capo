"""Generated from Smithy shape ``com.amazonaws.appsync#ListApisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.apis
    import capo_appsync.types.pagination_token


class ListApisResponse(TypedDict, closed=True):
    apis: NotRequired["capo_appsync.types.apis.Apis"]
    """<p>The <code>Api</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApisResponse:
    out: ListApisResponse = {}  # type: ignore[typeddict-item]
    if data.get("apis") is not None:
        import capo_appsync.types.apis

        out["apis"] = capo_appsync.types.apis._deserialize_json(data["apis"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
