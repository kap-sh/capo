"""Generated from Smithy shape ``com.amazonaws.macie2#Range``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class Range(TypedDict, closed=True):
    end: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The number of lines from the beginning of the file to the end of the sensitive data.</p>"""
    start: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The number of lines from the beginning of the file to the beginning of the sensitive data.</p>"""
    start_column: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The number of characters, with spaces and starting from 1, from the beginning of the first line that contains the sensitive data (start) to the beginning of the sensitive data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Range:
    out: Range = {}  # type: ignore[typeddict-item]
    if data.get("end") is not None:
        out["end"] = data["end"]
    if data.get("start") is not None:
        out["start"] = data["start"]
    if data.get("startColumn") is not None:
        out["start_column"] = data["startColumn"]
    return out
