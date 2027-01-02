"""Generated from Smithy shape ``com.amazonaws.inspector2#EcrConfigurationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.ecr_rescan_duration_state


class EcrConfigurationState(TypedDict, closed=True):
    rescan_duration_state: NotRequired[
        "capo_inspector2.types.ecr_rescan_duration_state.EcrRescanDurationState"
    ]
    """<p>An object that contains details about the state of the ECR re-scan settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EcrConfigurationState:
    out: EcrConfigurationState = {}  # type: ignore[typeddict-item]
    if data.get("rescanDurationState") is not None:
        import capo_inspector2.types.ecr_rescan_duration_state

        out["rescan_duration_state"] = (
            capo_inspector2.types.ecr_rescan_duration_state._deserialize_json(
                data["rescanDurationState"]
            )
        )
    return out
