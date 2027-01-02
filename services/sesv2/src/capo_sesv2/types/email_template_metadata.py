"""Generated from Smithy shape ``com.amazonaws.sesv2#EmailTemplateMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_template_name
    import capo_sesv2.types.timestamp


class EmailTemplateMetadata(TypedDict, closed=True):
    template_name: NotRequired["capo_sesv2.types.email_template_name.EmailTemplateName"]
    """<p>The name of the template.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time and date the template was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmailTemplateMetadata:
    out: EmailTemplateMetadata = {}  # type: ignore[typeddict-item]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    return out
