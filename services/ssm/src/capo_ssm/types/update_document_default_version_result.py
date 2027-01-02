"""Generated from Smithy shape ``com.amazonaws.ssm#UpdateDocumentDefaultVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_default_version_description


class UpdateDocumentDefaultVersionResult(TypedDict, closed=True):
    description: NotRequired[
        "capo_ssm.types.document_default_version_description.DocumentDefaultVersionDescription"
    ]
    """<p>The description of a custom document that you want to set as the default version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateDocumentDefaultVersionResult:
    out: UpdateDocumentDefaultVersionResult = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        import capo_ssm.types.document_default_version_description

        out["description"] = (
            capo_ssm.types.document_default_version_description._deserialize_aws_json_1_1(
                data["Description"]
            )
        )
    return out
