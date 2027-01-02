"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselineDriftStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.enabled_baseline_drift_types


class EnabledBaselineDriftStatusSummary(TypedDict, closed=True):
    types: NotRequired[
        "capo_controltower.types.enabled_baseline_drift_types.EnabledBaselineDriftTypes"
    ]
    """<p>The types of drift that can be detected for an enabled baseline. Amazon Web Services Control Tower detects inheritance drift on enabled baselines that apply at the OU level. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnabledBaselineDriftStatusSummary:
    out: EnabledBaselineDriftStatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("types") is not None:
        import capo_controltower.types.enabled_baseline_drift_types

        out["types"] = (
            capo_controltower.types.enabled_baseline_drift_types._deserialize_json(
                data["types"]
            )
        )
    return out
