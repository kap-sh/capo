"""Generated from Smithy shape ``com.amazonaws.notifications#MessageComponents``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.dimensions
    import capo_notifications.types.text_part_reference


class MessageComponents(TypedDict, closed=True):
    headline: NotRequired[
        "capo_notifications.types.text_part_reference.TextPartReference"
    ]
    """<p>A sentence long summary. For example, titles or an email subject line.</p>"""
    paragraph_summary: NotRequired[
        "capo_notifications.types.text_part_reference.TextPartReference"
    ]
    """<p>A paragraph long or multiple sentence summary. For example, Amazon Q Developer in chat applications notifications.</p>"""
    complete_description: NotRequired[
        "capo_notifications.types.text_part_reference.TextPartReference"
    ]
    """<p>A complete summary with all possible relevant information.</p>"""
    markup_description: NotRequired[
        "capo_notifications.types.text_part_reference.TextPartReference"
    ]
    """<p>A rich description in Portable Text format, which you can convert to markup formats such as HTML, Markdown, or plain text. Channels that don't support rich rendering ignore this field and use the plain text components instead.</p>"""
    dimensions: NotRequired["capo_notifications.types.dimensions.Dimensions"]
    """<p>A list of properties in key-value pairs. Pairs are shown in order of importance from most important to least important. Channels may limit the number of dimensions shown to the notification viewer.</p> <note> <p>Included dimensions, keys, and values are subject to change.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageComponents:
    out: MessageComponents = {}  # type: ignore[typeddict-item]
    if data.get("headline") is not None:
        out["headline"] = data["headline"]
    if data.get("paragraphSummary") is not None:
        out["paragraph_summary"] = data["paragraphSummary"]
    if data.get("completeDescription") is not None:
        out["complete_description"] = data["completeDescription"]
    if data.get("markupDescription") is not None:
        out["markup_description"] = data["markupDescription"]
    if data.get("dimensions") is not None:
        import capo_notifications.types.dimensions

        out["dimensions"] = capo_notifications.types.dimensions._deserialize_json(
            data["dimensions"]
        )
    return out
