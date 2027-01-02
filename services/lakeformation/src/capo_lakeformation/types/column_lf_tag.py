"""Generated from Smithy shape ``com.amazonaws.lakeformation#ColumnLFTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tags_list
    import capo_lakeformation.types.name_string


class ColumnLFTag(TypedDict, closed=True):
    name: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The name of a column resource.</p>"""
    lf_tags: NotRequired["capo_lakeformation.types.lf_tags_list.LFTagsList"]
    """<p>The LF-tags attached to a column resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ColumnLFTag:
    out: ColumnLFTag = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LFTags") is not None:
        import capo_lakeformation.types.lf_tags_list

        out["lf_tags"] = capo_lakeformation.types.lf_tags_list._deserialize_json(
            data["LFTags"]
        )
    return out
