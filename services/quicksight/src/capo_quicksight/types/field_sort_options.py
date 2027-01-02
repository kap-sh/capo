"""Generated from Smithy shape ``com.amazonaws.quicksight#FieldSortOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.column_sort
    import capo_quicksight.types.field_sort


class FieldSortOptions(TypedDict, closed=True):
    field_sort: NotRequired["capo_quicksight.types.field_sort.FieldSort"]
    """<p>The sort configuration for a field in a field well.</p>"""
    column_sort: NotRequired["capo_quicksight.types.column_sort.ColumnSort"]
    """<p>The sort configuration for a column that is not used in a field well.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldSortOptions) -> dict:
    out: dict = {}
    if "field_sort" in value:
        import capo_quicksight.types.field_sort

        out["FieldSort"] = capo_quicksight.types.field_sort._serialize_json(
            value["field_sort"]
        )
    if "column_sort" in value:
        import capo_quicksight.types.column_sort

        out["ColumnSort"] = capo_quicksight.types.column_sort._serialize_json(
            value["column_sort"]
        )
    return out


def _deserialize_json(data: dict) -> FieldSortOptions:
    out: FieldSortOptions = {}  # type: ignore[typeddict-item]
    if data.get("FieldSort") is not None:
        import capo_quicksight.types.field_sort

        out["field_sort"] = capo_quicksight.types.field_sort._deserialize_json(
            data["FieldSort"]
        )
    if data.get("ColumnSort") is not None:
        import capo_quicksight.types.column_sort

        out["column_sort"] = capo_quicksight.types.column_sort._deserialize_json(
            data["ColumnSort"]
        )
    return out
