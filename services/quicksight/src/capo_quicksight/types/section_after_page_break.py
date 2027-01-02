"""Generated from Smithy shape ``com.amazonaws.quicksight#SectionAfterPageBreak``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.section_page_break_status


class SectionAfterPageBreak(TypedDict, closed=True):
    status: NotRequired[
        "capo_quicksight.types.section_page_break_status.SectionPageBreakStatus"
    ]
    """<p>The option that enables or disables a page break at the end of a section.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SectionAfterPageBreak) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_quicksight.types.section_page_break_status

        out["Status"] = capo_quicksight.types.section_page_break_status._serialize_json(
            value["status"]
        )
    return out


def _deserialize_json(data: dict) -> SectionAfterPageBreak:
    out: SectionAfterPageBreak = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_quicksight.types.section_page_break_status

        out["status"] = (
            capo_quicksight.types.section_page_break_status._deserialize_json(
                data["Status"]
            )
        )
    return out
