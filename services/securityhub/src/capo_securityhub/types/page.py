"""Generated from Smithy shape ``com.amazonaws.securityhub#Page``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.long
    import capo_securityhub.types.range


class Page(TypedDict, closed=True):
    page_number: NotRequired["capo_securityhub.types.long.Long"]
    """<p>The page number of the page that contains the sensitive data.</p>"""
    line_range: NotRequired["capo_securityhub.types.range.Range"]
    """<p>An occurrence of sensitive data detected in a non-binary text file or a Microsoft Word file. Non-binary text files include files such as HTML, XML, JSON, and TXT files.</p>"""
    offset_range: NotRequired["capo_securityhub.types.range.Range"]
    """<p>An occurrence of sensitive data detected in a binary text file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Page) -> dict:
    out: dict = {}
    if "page_number" in value:
        out["PageNumber"] = value["page_number"]
    if "line_range" in value:
        import capo_securityhub.types.range

        out["LineRange"] = capo_securityhub.types.range._serialize_json(
            value["line_range"]
        )
    if "offset_range" in value:
        import capo_securityhub.types.range

        out["OffsetRange"] = capo_securityhub.types.range._serialize_json(
            value["offset_range"]
        )
    return out


def _deserialize_json(data: dict) -> Page:
    out: Page = {}  # type: ignore[typeddict-item]
    if data.get("PageNumber") is not None:
        out["page_number"] = data["PageNumber"]
    if data.get("LineRange") is not None:
        import capo_securityhub.types.range

        out["line_range"] = capo_securityhub.types.range._deserialize_json(
            data["LineRange"]
        )
    if data.get("OffsetRange") is not None:
        import capo_securityhub.types.range

        out["offset_range"] = capo_securityhub.types.range._deserialize_json(
            data["OffsetRange"]
        )
    return out
