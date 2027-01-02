"""Generated from Smithy shape ``com.amazonaws.macie2#Page``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.range


class Page(TypedDict, closed=True):
    line_range: NotRequired["capo_macie2.types.range.Range"]
    """<p>Reserved for future use.</p>"""
    offset_range: NotRequired["capo_macie2.types.range.Range"]
    """<p>Reserved for future use.</p>"""
    page_number: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The page number of the page that contains the sensitive data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Page:
    out: Page = {}  # type: ignore[typeddict-item]
    if data.get("lineRange") is not None:
        import capo_macie2.types.range

        out["line_range"] = capo_macie2.types.range._deserialize_json(data["lineRange"])
    if data.get("offsetRange") is not None:
        import capo_macie2.types.range

        out["offset_range"] = capo_macie2.types.range._deserialize_json(
            data["offsetRange"]
        )
    if data.get("pageNumber") is not None:
        out["page_number"] = data["pageNumber"]
    return out
