"""Generated from Smithy shape ``com.amazonaws.ses#CreateTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.template


class CreateTemplateRequest(TypedDict, closed=True):
    template: "capo_ses.types.template.Template"
    """<p>The content of the email, composed of a subject line and either an HTML part or a text-only part.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateTemplateRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.template

    capo_ses.types.template._serialize_query(
        value["template"], pairs, f"{key_prefix}Template"
    )
