"""Generated from Smithy shape ``com.amazonaws.textract#AnalyzeExpenseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document_metadata
    import capo_textract.types.expense_document_list


class AnalyzeExpenseResponse(TypedDict, closed=True):
    document_metadata: NotRequired[
        "capo_textract.types.document_metadata.DocumentMetadata"
    ]
    expense_documents: NotRequired[
        "capo_textract.types.expense_document_list.ExpenseDocumentList"
    ]
    """<p>The expenses detected by Amazon Textract.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnalyzeExpenseResponse:
    out: AnalyzeExpenseResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_aws_json_1_1(
                data["DocumentMetadata"]
            )
        )
    if data.get("ExpenseDocuments") is not None:
        import capo_textract.types.expense_document_list

        out["expense_documents"] = (
            capo_textract.types.expense_document_list._deserialize_aws_json_1_1(
                data["ExpenseDocuments"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AnalyzeExpenseResponse:
    out: AnalyzeExpenseResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_cbor(
                data["DocumentMetadata"]
            )
        )
    if data.get("ExpenseDocuments") is not None:
        import capo_textract.types.expense_document_list

        out["expense_documents"] = (
            capo_textract.types.expense_document_list._deserialize_cbor(
                data["ExpenseDocuments"]
            )
        )
    return out
