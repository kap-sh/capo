"""Generated from Smithy shape ``com.amazonaws.coda#StringFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.filter_comparison
    import capo_coda.types.filter_value


class StringFilter(TypedDict, closed=True):
    comparison: "capo_coda.types.filter_comparison.FilterComparison"
    """<p>The comparison applied to <code>Value</code>.</p>"""
    value: NotRequired["capo_coda.types.filter_value.FilterValue"]
    """<p>The value to compare with the attribute. If the condition has no value, the request fails.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StringFilter) -> dict:
    out: dict = {}
    import capo_coda.types.filter_comparison

    out["Comparison"] = capo_coda.types.filter_comparison._serialize_aws_json_1_0(
        value["comparison"]
    )
    if "value" in value:
        out["Value"] = value["value"]
    return out
