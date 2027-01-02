"""Generated from Smithy shape ``com.amazonaws.coda#RenewalStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.filter_comparison
    import capo_coda.types.renewal_status


class RenewalStatusFilter(TypedDict, closed=True):
    comparison: "capo_coda.types.filter_comparison.FilterComparison"
    """<p>The comparison applied to <code>Value</code>.</p>"""
    value: NotRequired["capo_coda.types.renewal_status.RenewalStatus"]
    """<p>The renewal status to compare with. If the condition has no value, the request fails.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RenewalStatusFilter) -> dict:
    out: dict = {}
    import capo_coda.types.filter_comparison

    out["Comparison"] = capo_coda.types.filter_comparison._serialize_aws_json_1_0(
        value["comparison"]
    )
    if "value" in value:
        import capo_coda.types.renewal_status

        out["Value"] = capo_coda.types.renewal_status._serialize_aws_json_1_0(
            value["value"]
        )
    return out
