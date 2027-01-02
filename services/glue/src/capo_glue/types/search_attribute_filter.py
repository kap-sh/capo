"""Generated from Smithy shape ``com.amazonaws.glue#SearchAttributeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.search_attribute
    import capo_glue.types.search_filter_comparator
    import capo_glue.types.search_filter_value


class SearchAttributeFilter(TypedDict, closed=True):
    attribute: "capo_glue.types.search_attribute.SearchAttribute"
    """<p>The attribute name to filter on.</p>"""
    comparator: NotRequired[
        "capo_glue.types.search_filter_comparator.SearchFilterComparator"
    ]
    """<p>The comparison operator. Valid values are <code>EQUALS</code>, <code>GREATER_THAN</code>, <code>GREATER_THAN_OR_EQUALS</code>, <code>LESS_THAN</code>, <code>LESS_THAN_OR_EQUALS</code>, and <code>NOT_EXISTS</code>. This field is required.</p>"""
    value: NotRequired["capo_glue.types.search_filter_value.SearchFilterValue"]
    """<p>The value to compare against.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchAttributeFilter) -> dict:
    out: dict = {}
    out["Attribute"] = value["attribute"]
    if "comparator" in value:
        import capo_glue.types.search_filter_comparator

        out["Comparator"] = (
            capo_glue.types.search_filter_comparator._serialize_aws_json_1_1(
                value["comparator"]
            )
        )
    if "value" in value:
        import capo_glue.types.search_filter_value

        out["Value"] = capo_glue.types.search_filter_value._serialize_aws_json_1_1(
            value["value"]
        )
    return out
