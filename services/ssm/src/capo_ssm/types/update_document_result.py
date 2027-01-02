"""Generated from Smithy shape ``com.amazonaws.ssm#UpdateDocumentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_description


class UpdateDocumentResult(TypedDict, closed=True):
    document_description: NotRequired[
        "capo_ssm.types.document_description.DocumentDescription"
    ]
    """<p>A description of the document that was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateDocumentResult:
    out: UpdateDocumentResult = {}  # type: ignore[typeddict-item]
    if data.get("DocumentDescription") is not None:
        import capo_ssm.types.document_description

        out["document_description"] = (
            capo_ssm.types.document_description._deserialize_aws_json_1_1(
                data["DocumentDescription"]
            )
        )
    return out
