"""Generated from Smithy shape ``com.amazonaws.coda#GrantTypeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.filter_comparison
    import capo_coda.types.grant_type


class GrantTypeFilter(TypedDict, closed=True):
    comparison: "capo_coda.types.filter_comparison.FilterComparison"
    """<p>The comparison applied to <code>Value</code>.</p>"""
    value: NotRequired["capo_coda.types.grant_type.GrantType"]
    """<p>The type to compare with. If the condition has no value, the request fails.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GrantTypeFilter) -> dict:
    out: dict = {}
    import capo_coda.types.filter_comparison

    out["Comparison"] = capo_coda.types.filter_comparison._serialize_aws_json_1_0(
        value["comparison"]
    )
    if "value" in value:
        import capo_coda.types.grant_type

        out["Value"] = capo_coda.types.grant_type._serialize_aws_json_1_0(
            value["value"]
        )
    return out
