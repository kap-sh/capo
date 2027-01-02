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
def _serialize_json(value: ListDocumentsRequest) -> dict:
    out: dict = {}
    return out
