"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListDocumentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_source_ids
    import capo_qbusiness.types.index_id
    import capo_qbusiness.types.max_results_integer_for_list_documents
    import capo_qbusiness.types.next_token


class ListDocumentsRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application id the documents are attached to.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the index the documents are attached to.</p>"""
    data_source_ids: NotRequired["capo_qbusiness.types.data_source_ids.DataSourceIds"]
    """<p>The identifier of the data sources the documents are attached to.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the <code>maxResults</code> response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of documents.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_documents.MaxResultsIntegerForListDocuments"
    ]
    """<p>The maximum number of documents to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDocumentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDocumentsRequest:
    out: ListDocumentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    if data.get("dataSourceIds") is not None:
        import capo_qbusiness.types.data_source_ids

        out["data_source_ids"] = capo_qbusiness.types.data_source_ids.deserialize_json(
            data["dataSourceIds"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
