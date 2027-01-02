"""Generated from Smithy shape ``com.amazonaws.sagemaker#UiTemplateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.template_content_sha256
    import capo_sagemaker.types.template_url


class UiTemplateInfo(TypedDict, closed=True):
    url: NotRequired["capo_sagemaker.types.template_url.TemplateUrl"]
    """<p>The URL for the user interface template.</p>"""
    content_sha256: NotRequired[
        "capo_sagemaker.types.template_content_sha256.TemplateContentSha256"
    ]
    """<p>The SHA-256 digest of the contents of the template.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UiTemplateInfo:
    out: UiTemplateInfo = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("ContentSha256") is not None:
        out["content_sha256"] = data["ContentSha256"]
    return out
