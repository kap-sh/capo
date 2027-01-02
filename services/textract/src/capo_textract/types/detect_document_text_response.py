"""Generated from Smithy shape ``com.amazonaws.textract#DetectDocumentTextResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.block_list
    import capo_textract.types.document_metadata
    import capo_textract.types.string


class DetectDocumentTextResponse(TypedDict, closed=True):
    document_metadata: NotRequired[
        "capo_textract.types.document_metadata.DocumentMetadata"
    ]
    """<p>Metadata about the document. It contains the number of pages that are detected in the document.</p>"""
    blocks: NotRequired["capo_textract.types.block_list.BlockList"]
    """<p>An array of <code>Block</code> objects that contain the text that's detected in the document.</p>"""
    detect_document_text_model_version: NotRequired["capo_textract.types.string.String"]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectDocumentTextResponse:
    out: DetectDocumentTextResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_aws_json_1_1(
                data["DocumentMetadata"]
            )
        )
    if data.get("Blocks") is not None:
        import capo_textract.types.block_list

        out["blocks"] = capo_textract.types.block_list._deserialize_aws_json_1_1(
            data["Blocks"]
        )
    if data.get("DetectDocumentTextModelVersion") is not None:
        out["detect_document_text_model_version"] = data[
            "DetectDocumentTextModelVersion"
        ]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DetectDocumentTextResponse:
    out: DetectDocumentTextResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_cbor(
                data["DocumentMetadata"]
            )
        )
    if data.get("Blocks") is not None:
        import capo_textract.types.block_list

        out["blocks"] = capo_textract.types.block_list._deserialize_cbor(data["Blocks"])
    if data.get("DetectDocumentTextModelVersion") is not None:
        out["detect_document_text_model_version"] = data[
            "DetectDocumentTextModelVersion"
        ]
    return out
