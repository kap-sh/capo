"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityTypeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_type
    import capo_coda.types.filter_comparison


class CapabilityTypeFilter(TypedDict, closed=True):
    comparison: "capo_coda.types.filter_comparison.FilterComparison"
    """<p>The comparison applied to <code>Value</code>.</p>"""
    value: NotRequired["capo_coda.types.capability_type.CapabilityType"]
    """<p>The type to compare with. If the condition has no value, the request fails.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilityTypeFilter) -> dict:
    out: dict = {}
    import capo_coda.types.filter_comparison

    out["Comparison"] = capo_coda.types.filter_comparison.serialize_aws_json_1_0(
        value["comparison"]
    )
    if "value" in value:
        import capo_coda.types.capability_type

        out["Value"] = capo_coda.types.capability_type.serialize_aws_json_1_0(
            value["value"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CapabilityTypeFilter:
    out: CapabilityTypeFilter = {}  # type: ignore[typeddict-item]
    if data.get("Comparison") is not None:
        import capo_coda.types.filter_comparison

        out["comparison"] = capo_coda.types.filter_comparison.deserialize_aws_json_1_0(
            data["Comparison"]
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_coda.types.filter_comparison.FilterComparison", ""
        )
    if data.get("Value") is not None:
        import capo_coda.types.capability_type

        out["value"] = capo_coda.types.capability_type.deserialize_aws_json_1_0(
            data["Value"]
        )
    return out
