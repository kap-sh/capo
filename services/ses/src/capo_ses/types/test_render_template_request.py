"""Generated from Smithy shape ``com.amazonaws.ses#TestRenderTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.template_data
    import capo_ses.types.template_name


class TestRenderTemplateRequest(TypedDict, closed=True):
    template_name: "capo_ses.types.template_name.TemplateName"
    """<p>The name of the template to render.</p>"""
    template_data: "capo_ses.types.template_data.TemplateData"
    """<p>A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TestRenderTemplateRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    pairs.append((f"{key_prefix}TemplateData", str(value["template_data"])))
