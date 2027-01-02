"""Generated from Smithy shape ``com.amazonaws.quicksight#BodySectionRepeatPageBreakConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.section_after_page_break


class BodySectionRepeatPageBreakConfiguration(TypedDict, closed=True):
    after: NotRequired[
        "capo_quicksight.types.section_after_page_break.SectionAfterPageBreak"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: BodySectionRepeatPageBreakConfiguration) -> dict:
    out: dict = {}
    if "after" in value:
        import capo_quicksight.types.section_after_page_break

        out["After"] = capo_quicksight.types.section_after_page_break._serialize_json(
            value["after"]
        )
    return out


def _deserialize_json(data: dict) -> BodySectionRepeatPageBreakConfiguration:
    out: BodySectionRepeatPageBreakConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("After") is not None:
        import capo_quicksight.types.section_after_page_break

        out["after"] = capo_quicksight.types.section_after_page_break._deserialize_json(
            data["After"]
        )
    return out
