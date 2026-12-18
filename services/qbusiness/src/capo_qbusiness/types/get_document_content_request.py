"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetDocumentContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.document_id
    import capo_qbusiness.types.index_id
    import capo_qbusiness.types.output_format


class GetDocumentContentRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier of the Amazon Q Business application containing the document. This ensures the request is scoped to the correct application environment and its associated security policies.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the index where documents are indexed.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the data source from which the document was ingested. This field is not present if the document is ingested by directly calling the BatchPutDocument API. If the document is from a file-upload data source, the datasource will be "uploaded-docs-file-stat-datasourceid".</p>"""
    document_id: "capo_qbusiness.types.document_id.DocumentId"
    """<p>The unique identifier of the document that is indexed via BatchPutDocument API or file-upload or connector sync. It is also found in chat or chatSync response.</p>"""
    output_format: NotRequired["capo_qbusiness.types.output_format.OutputFormat"]
    """<p>Document outputFormat. Defaults to RAW if not selected.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDocumentContentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDocumentContentRequest:
    out: GetDocumentContentRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    else:
        out["document_id"] = ""
    if data.get("outputFormat") is not None:
        import capo_qbusiness.types.output_format

        out["output_format"] = capo_qbusiness.types.output_format.deserialize_json(
            data["outputFormat"]
        )
    return out
