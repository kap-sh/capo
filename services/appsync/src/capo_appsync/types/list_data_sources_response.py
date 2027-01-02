"""Generated from Smithy shape ``com.amazonaws.appsync#ListDataSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.data_sources
    import capo_appsync.types.pagination_token


class ListDataSourcesResponse(TypedDict, closed=True):
    data_sources: NotRequired["capo_appsync.types.data_sources.DataSources"]
    """<p>The <code>DataSource</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier to pass in the next request to this operation to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSourcesResponse:
    out: ListDataSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataSources") is not None:
        import capo_appsync.types.data_sources

        out["data_sources"] = capo_appsync.types.data_sources._deserialize_json(
            data["dataSources"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
