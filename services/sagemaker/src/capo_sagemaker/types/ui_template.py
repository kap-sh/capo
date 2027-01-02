"""Generated from Smithy shape ``com.amazonaws.sagemaker#UiTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.template_content


class UiTemplate(TypedDict, closed=True):
    content: NotRequired["capo_sagemaker.types.template_content.TemplateContent"]
    """<p>The content of the Liquid template for the worker user interface.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UiTemplate) -> dict:
    out: dict = {}
    if "content" in value:
        out["Content"] = value["content"]
    return out
