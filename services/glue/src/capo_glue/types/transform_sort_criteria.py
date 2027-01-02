"""Generated from Smithy shape ``com.amazonaws.glue#TransformSortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.sort_direction_type
    import capo_glue.types.transform_sort_column_type


class TransformSortCriteria(TypedDict, closed=True):
    column: "capo_glue.types.transform_sort_column_type.TransformSortColumnType"
    """<p>The column to be used in the sorting criteria that are associated with the machine learning transform.</p>"""
    sort_direction: "capo_glue.types.sort_direction_type.SortDirectionType"
    """<p>The sort direction to be used in the sorting criteria that are associated with the machine learning transform.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TransformSortCriteria) -> dict:
    out: dict = {}
    import capo_glue.types.transform_sort_column_type

    out["Column"] = capo_glue.types.transform_sort_column_type._serialize_aws_json_1_1(
        value["column"]
    )
    import capo_glue.types.sort_direction_type

    out["SortDirection"] = capo_glue.types.sort_direction_type._serialize_aws_json_1_1(
        value["sort_direction"]
    )
    return out
