"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListDataSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_sources
    import capo_qbusiness.types.next_token


class ListDataSourcesResponse(TypedDict, closed=True):
    data_sources: NotRequired["capo_qbusiness.types.data_sources.DataSources"]
    """<p>An array of summary information for one or more data source connector.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token. You can use this token in a subsequent request to retrieve the next set of data source connectors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSourcesResponse:
    out: ListDataSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataSources") is not None:
        import capo_qbusiness.types.data_sources

        out["data_sources"] = capo_qbusiness.types.data_sources._deserialize_json(
            data["dataSources"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
