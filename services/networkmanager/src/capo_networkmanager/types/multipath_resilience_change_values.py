"""Generated from Smithy shape ``com.amazonaws.networkmanager#MultipathResilienceChangeValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.edge_set_list
    import capo_networkmanager.types.multipath_resilience_mode


class MultipathResilienceChangeValues(TypedDict, closed=True):
    mode: NotRequired[
        "capo_networkmanager.types.multipath_resilience_mode.MultipathResilienceMode"
    ]
    """<p>The mode (best-effort/disabled) of multipath resilience.</p>"""
    edge_sets: NotRequired["capo_networkmanager.types.edge_set_list.EdgeSetList"]
    """<p>A set of two edge locations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MultipathResilienceChangeValues:
    out: MultipathResilienceChangeValues = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_networkmanager.types.multipath_resilience_mode

        out["mode"] = (
            capo_networkmanager.types.multipath_resilience_mode._deserialize_json(
                data["Mode"]
            )
        )
    if data.get("EdgeSets") is not None:
        import capo_networkmanager.types.edge_set_list

        out["edge_sets"] = capo_networkmanager.types.edge_set_list._deserialize_json(
            data["EdgeSets"]
        )
    return out
