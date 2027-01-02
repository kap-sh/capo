"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_status
    import capo_inspector2.types.cis_scan_status_comparison


class CisScanStatusFilter(TypedDict, closed=True):
    comparison: (
        "capo_inspector2.types.cis_scan_status_comparison.CisScanStatusComparison"
    )
    """<p>The filter comparison value.</p>"""
    value: "capo_inspector2.types.cis_scan_status.CisScanStatus"
    """<p>The filter value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CisScanStatusFilter) -> dict:
    out: dict = {}
    import capo_inspector2.types.cis_scan_status_comparison

    out["comparison"] = (
        capo_inspector2.types.cis_scan_status_comparison._serialize_json(
            value["comparison"]
        )
    )
    import capo_inspector2.types.cis_scan_status

    out["value"] = capo_inspector2.types.cis_scan_status._serialize_json(value["value"])
    return out
