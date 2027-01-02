"""Generated from Smithy shape ``com.amazonaws.lakeformation#TaggedTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.column_lf_tags_list
    import capo_lakeformation.types.lf_tags_list
    import capo_lakeformation.types.table_resource


class TaggedTable(TypedDict, closed=True):
    table: NotRequired["capo_lakeformation.types.table_resource.TableResource"]
    """<p>A table that has LF-tags attached to it.</p>"""
    lf_tag_on_database: NotRequired["capo_lakeformation.types.lf_tags_list.LFTagsList"]
    """<p>A list of LF-tags attached to the database where the table resides.</p>"""
    lf_tags_on_table: NotRequired["capo_lakeformation.types.lf_tags_list.LFTagsList"]
    """<p>A list of LF-tags attached to the table.</p>"""
    lf_tags_on_columns: NotRequired[
        "capo_lakeformation.types.column_lf_tags_list.ColumnLFTagsList"
    ]
    """<p>A list of LF-tags attached to columns in the table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaggedTable:
    out: TaggedTable = {}  # type: ignore[typeddict-item]
    if data.get("Table") is not None:
        import capo_lakeformation.types.table_resource

        out["table"] = capo_lakeformation.types.table_resource._deserialize_json(
            data["Table"]
        )
    if data.get("LFTagOnDatabase") is not None:
        import capo_lakeformation.types.lf_tags_list

        out["lf_tag_on_database"] = (
            capo_lakeformation.types.lf_tags_list._deserialize_json(
                data["LFTagOnDatabase"]
            )
        )
    if data.get("LFTagsOnTable") is not None:
        import capo_lakeformation.types.lf_tags_list

        out["lf_tags_on_table"] = (
            capo_lakeformation.types.lf_tags_list._deserialize_json(
                data["LFTagsOnTable"]
            )
        )
    if data.get("LFTagsOnColumns") is not None:
        import capo_lakeformation.types.column_lf_tags_list

        out["lf_tags_on_columns"] = (
            capo_lakeformation.types.column_lf_tags_list._deserialize_json(
                data["LFTagsOnColumns"]
            )
        )
    return out
