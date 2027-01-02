"""Generated from Smithy shape ``com.amazonaws.glue#SortCriterion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.sort
    import capo_glue.types.value_string


class SortCriterion(TypedDict, closed=True):
    field_name: NotRequired["capo_glue.types.value_string.ValueString"]
    """<p>The name of the field on which to sort.</p>"""
    sort: NotRequired["capo_glue.types.sort.Sort"]
    """<p>An ascending or descending sort.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortCriterion) -> dict:
    out: dict = {}
    if "field_name" in value:
        out["FieldName"] = value["field_name"]
    if "sort" in value:
        import capo_glue.types.sort

        out["Sort"] = capo_glue.types.sort._serialize_aws_json_1_1(value["sort"])
    return out
