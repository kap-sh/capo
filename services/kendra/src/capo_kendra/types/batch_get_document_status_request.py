"""Generated from Smithy shape ``com.amazonaws.kendra#BatchGetDocumentStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_info_list
    import capo_kendra.types.index_id


class BatchGetDocumentStatusRequest(TypedDict, closed=True):
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index to add documents to. The index ID is returned by the <a href="https://docs.aws.amazon.com/kendra/latest/dg/API_CreateIndex.html">CreateIndex </a> API.</p>"""
    document_info_list: "capo_kendra.types.document_info_list.DocumentInfoList"
    """<p>A list of <code>DocumentInfo</code> objects that identify the documents for which to get the status. You identify the documents by their document ID and optional attributes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetDocumentStatusRequest) -> dict:
    out: dict = {}
    out["IndexId"] = value["index_id"]
    import capo_kendra.types.document_info_list

    out["DocumentInfoList"] = (
        capo_kendra.types.document_info_list._serialize_aws_json_1_1(
            value["document_info_list"]
        )
    )
    return out
