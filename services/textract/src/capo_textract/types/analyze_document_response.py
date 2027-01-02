"""Generated from Smithy shape ``com.amazonaws.textract#AnalyzeDocumentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.block_list
    import capo_textract.types.document_metadata
    import capo_textract.types.human_loop_activation_output
    import capo_textract.types.string


class AnalyzeDocumentResponse(TypedDict, closed=True):
    document_metadata: NotRequired[
        "capo_textract.types.document_metadata.DocumentMetadata"
    ]
    """<p>Metadata about the analyzed document. An example is the number of pages.</p>"""
    blocks: NotRequired["capo_textract.types.block_list.BlockList"]
    """<p>The items that are detected and analyzed by <code>AnalyzeDocument</code>.</p>"""
    human_loop_activation_output: NotRequired[
        "capo_textract.types.human_loop_activation_output.HumanLoopActivationOutput"
    ]
    """<p>Shows the results of the human in the loop evaluation.</p>"""
    analyze_document_model_version: NotRequired["capo_textract.types.string.String"]
    """<p>The version of the model used to analyze the document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnalyzeDocumentResponse:
    out: AnalyzeDocumentResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("HumanLoopActivationOutput") is not None:
        import capo_textract.types.human_loop_activation_output

        out["human_loop_activation_output"] = (
            capo_textract.types.human_loop_activation_output._deserialize_aws_json_1_1(
                data["HumanLoopActivationOutput"]
            )
        )
    if data.get("AnalyzeDocumentModelVersion") is not None:
        out["analyze_document_model_version"] = data["AnalyzeDocumentModelVersion"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AnalyzeDocumentResponse:
    out: AnalyzeDocumentResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("HumanLoopActivationOutput") is not None:
        import capo_textract.types.human_loop_activation_output

        out["human_loop_activation_output"] = (
            capo_textract.types.human_loop_activation_output._deserialize_cbor(
                data["HumanLoopActivationOutput"]
            )
        )
    if data.get("AnalyzeDocumentModelVersion") is not None:
        out["analyze_document_model_version"] = data["AnalyzeDocumentModelVersion"]
    return out
