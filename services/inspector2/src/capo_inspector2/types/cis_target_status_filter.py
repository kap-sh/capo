"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTargetStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_target_status
    import capo_inspector2.types.cis_target_status_comparison


class CisTargetStatusFilter(TypedDict, closed=True):
    comparison: (
        "capo_inspector2.types.cis_target_status_comparison.CisTargetStatusComparison"
    )
    """<p>The comparison value of the CIS target status filter.</p>"""
    value: "capo_inspector2.types.cis_target_status.CisTargetStatus"
    """<p>The value of the CIS target status filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CisTargetStatusFilter) -> dict:
    out: dict = {}
    import capo_inspector2.types.cis_target_status_comparison

    out["comparison"] = (
        capo_inspector2.types.cis_target_status_comparison._serialize_json(
            value["comparison"]
        )
    )
    import capo_inspector2.types.cis_target_status

    out["value"] = capo_inspector2.types.cis_target_status._serialize_json(
        value["value"]
    )
    return out
