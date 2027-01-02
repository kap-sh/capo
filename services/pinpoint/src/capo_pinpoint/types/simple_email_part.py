"""Generated from Smithy shape ``com.amazonaws.pinpoint#SimpleEmailPart``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class SimpleEmailPart(TypedDict, closed=True):
    charset: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The applicable character set for the message content.</p>"""
    data: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The textual data of the message content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SimpleEmailPart) -> dict:
    out: dict = {}
    if "charset" in value:
        out["Charset"] = value["charset"]
    if "data" in value:
        out["Data"] = value["data"]
    return out
