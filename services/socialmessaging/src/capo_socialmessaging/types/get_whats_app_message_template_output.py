"""Generated from Smithy shape ``com.amazonaws.socialmessaging#GetWhatsAppMessageTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_template


class GetWhatsAppMessageTemplateOutput(TypedDict, closed=True):
    template: NotRequired["capo_socialmessaging.types.meta_template.MetaTemplate"]
    """<p>The complete template definition as a JSON string (maximum 6000 characters).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWhatsAppMessageTemplateOutput:
    out: GetWhatsAppMessageTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("template") is not None:
        out["template"] = data["template"]
    return out
