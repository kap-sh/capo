"""Generated from Smithy shape ``com.amazonaws.controltower#GetEnabledBaselineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.enabled_baseline_details


class GetEnabledBaselineOutput(TypedDict, closed=True):
    enabled_baseline_details: NotRequired[
        "capo_controltower.types.enabled_baseline_details.EnabledBaselineDetails"
    ]
    """<p>Details of the <code>EnabledBaseline</code> resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEnabledBaselineOutput:
    out: GetEnabledBaselineOutput = {}  # type: ignore[typeddict-item]
    if data.get("enabledBaselineDetails") is not None:
        import capo_controltower.types.enabled_baseline_details

        out["enabled_baseline_details"] = (
            capo_controltower.types.enabled_baseline_details._deserialize_json(
                data["enabledBaselineDetails"]
            )
        )
    return out
