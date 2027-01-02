"""Generated from Smithy shape ``com.amazonaws.applicationsignals#GetServiceLevelObjectiveOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_application_signals.errors import DeserializationError

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_objective


class GetServiceLevelObjectiveOutput(TypedDict, closed=True):
    slo: "capo_application_signals.types.service_level_objective.ServiceLevelObjective"
    """<p>A structure containing the information about the SLO.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceLevelObjectiveOutput:
    out: GetServiceLevelObjectiveOutput = {}  # type: ignore[typeddict-item]
    if data.get("Slo") is not None:
        import capo_application_signals.types.service_level_objective

        out["slo"] = (
            capo_application_signals.types.service_level_objective._deserialize_json(
                data["Slo"]
            )
        )
    else:
        raise DeserializationError("GetServiceLevelObjectiveOutput.slo required")
    return out
