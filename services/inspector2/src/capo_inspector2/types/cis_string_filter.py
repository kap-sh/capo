"""Generated from Smithy shape ``com.amazonaws.inspector2#CisStringFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_string_comparison


class CisStringFilter(TypedDict, closed=True):
    comparison: "capo_inspector2.types.cis_string_comparison.CisStringComparison"
    """<p>The comparison value of the CIS string filter.</p>"""
    value: "str"
    """<p>The value of the CIS string filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CisStringFilter) -> dict:
    out: dict = {}
    import capo_inspector2.types.cis_string_comparison

    out["comparison"] = capo_inspector2.types.cis_string_comparison._serialize_json(
        value["comparison"]
    )
    out["value"] = value["value"]
    return out
