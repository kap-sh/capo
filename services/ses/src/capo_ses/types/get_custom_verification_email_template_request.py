"""Generated from Smithy shape ``com.amazonaws.ses#GetCustomVerificationEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.template_name


class GetCustomVerificationEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_ses.types.template_name.TemplateName"
    """<p>The name of the custom verification email template to retrieve.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetCustomVerificationEmailTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
