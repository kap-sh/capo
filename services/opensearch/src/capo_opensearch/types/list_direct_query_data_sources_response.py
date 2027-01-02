"""Generated from Smithy shape ``com.amazonaws.opensearch#ListDirectQueryDataSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.direct_query_data_source_list
    import capo_opensearch.types.next_token


class ListDirectQueryDataSourcesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    direct_query_data_sources: NotRequired[
        "capo_opensearch.types.direct_query_data_source_list.DirectQueryDataSourceList"
    ]
    """<p> A list of the direct query data sources that are returned by the <code>ListDirectQueryDataSources</code> API operation. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDirectQueryDataSourcesResponse:
    out: ListDirectQueryDataSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DirectQueryDataSources") is not None:
        import capo_opensearch.types.direct_query_data_source_list

        out["direct_query_data_sources"] = (
            capo_opensearch.types.direct_query_data_source_list._deserialize_json(
                data["DirectQueryDataSources"]
            )
        )
    return out
