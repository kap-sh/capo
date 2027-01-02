"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeDocumentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_description


class DescribeDocumentResult(TypedDict, closed=True):
    document: NotRequired["capo_ssm.types.document_description.DocumentDescription"]
    """<p>Information about the SSM document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDocumentResult:
    out: DescribeDocumentResult = {}  # type: ignore[typeddict-item]
    if data.get("Document") is not None:
        import capo_ssm.types.document_description

        out["document"] = capo_ssm.types.document_description._deserialize_aws_json_1_1(
            data["Document"]
        )
    return out
