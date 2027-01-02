"""Generated from Smithy shape ``com.amazonaws.inspector2#RuntimeReachabilityFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.runtime_reachability
    import capo_inspector2.types.runtime_reachability_comparison


class RuntimeReachabilityFilter(TypedDict, closed=True):
    comparison: "capo_inspector2.types.runtime_reachability_comparison.RuntimeReachabilityComparison"
    """<p>The operator to use when comparing values in the filter.</p>"""
    value: "capo_inspector2.types.runtime_reachability.RuntimeReachability"
    """<p>The runtime reachability status to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuntimeReachabilityFilter) -> dict:
    out: dict = {}
    out["comparison"] = value["comparison"]
    out["value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> RuntimeReachabilityFilter:
    out: RuntimeReachabilityFilter = {}  # type: ignore[typeddict-item]
    if data.get("comparison") is not None:
        out["comparison"] = data["comparison"]
    else:
        out["comparison"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    return out
