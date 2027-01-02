"""Generated from Smithy shape ``com.amazonaws.lakeformation#TaggedDatabase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.database_resource
    import capo_lakeformation.types.lf_tags_list


class TaggedDatabase(TypedDict, closed=True):
    database: NotRequired["capo_lakeformation.types.database_resource.DatabaseResource"]
    """<p>A database that has LF-tags attached to it.</p>"""
    lf_tags: NotRequired["capo_lakeformation.types.lf_tags_list.LFTagsList"]
    """<p>A list of LF-tags attached to the database.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaggedDatabase:
    out: TaggedDatabase = {}  # type: ignore[typeddict-item]
    if data.get("Database") is not None:
        import capo_lakeformation.types.database_resource

        out["database"] = capo_lakeformation.types.database_resource._deserialize_json(
            data["Database"]
        )
    if data.get("LFTags") is not None:
        import capo_lakeformation.types.lf_tags_list

        out["lf_tags"] = capo_lakeformation.types.lf_tags_list._deserialize_json(
            data["LFTags"]
        )
    return out
