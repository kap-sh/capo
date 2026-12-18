"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListDataSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.index_id
    import capo_qbusiness.types.max_results_integer_for_list_data_sources
    import capo_qbusiness.types.next_token


class ListDataSourcesRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application linked to the data source connectors.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the index used with one or more data source connectors.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the <code>maxResults</code> response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business data source connectors.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_data_sources.MaxResultsIntegerForListDataSources"
    ]
    """<p>The maximum number of data source connectors to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataSourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDataSourcesRequest:
    out: ListDataSourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
