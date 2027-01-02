"""Generated from Smithy shape ``com.amazonaws.sesv2#Body``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.content


class Body(TypedDict, closed=True):
    text: NotRequired["capo_sesv2.types.content.Content"]
    """<p>An object that represents the version of the message that is displayed in email clients that don't support HTML, or clients where the recipient has disabled HTML rendering.</p>"""
    html: NotRequired["capo_sesv2.types.content.Content"]
    """<p>An object that represents the version of the message that is displayed in email clients that support HTML. HTML messages can include formatted text, hyperlinks, images, and more. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Body) -> dict:
    out: dict = {}
    if "text" in value:
        import capo_sesv2.types.content

        out["Text"] = capo_sesv2.types.content._serialize_json(value["text"])
    if "html" in value:
        import capo_sesv2.types.content

        out["Html"] = capo_sesv2.types.content._serialize_json(value["html"])
    return out
