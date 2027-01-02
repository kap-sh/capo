"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentDefaultVersionDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_name
    import capo_ssm.types.document_version
    import capo_ssm.types.document_version_name


class DocumentDefaultVersionDescription(TypedDict, closed=True):
    name: NotRequired["capo_ssm.types.document_name.DocumentName"]
    """<p>The name of the document.</p>"""
    default_version: NotRequired["capo_ssm.types.document_version.DocumentVersion"]
    """<p>The default version of the document.</p>"""
    default_version_name: NotRequired[
        "capo_ssm.types.document_version_name.DocumentVersionName"
    ]
    """<p>The default version of the artifact associated with the document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DocumentDefaultVersionDescription:
    out: DocumentDefaultVersionDescription = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("DefaultVersion") is not None:
        out["default_version"] = data["DefaultVersion"]
    if data.get("DefaultVersionName") is not None:
        out["default_version_name"] = data["DefaultVersionName"]
    return out
