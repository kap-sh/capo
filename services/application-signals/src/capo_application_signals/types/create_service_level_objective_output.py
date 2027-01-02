"""Generated from Smithy shape ``com.amazonaws.applicationsignals#CreateServiceLevelObjectiveOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_application_signals.errors import DeserializationError

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_objective


class CreateServiceLevelObjectiveOutput(TypedDict, closed=True):
    slo: "capo_application_signals.types.service_level_objective.ServiceLevelObjective"
    """<p>A structure that contains information about the SLO that you just created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceLevelObjectiveOutput:
    out: CreateServiceLevelObjectiveOutput = {}  # type: ignore[typeddict-item]
    if data.get("Slo") is not None:
        import capo_application_signals.types.service_level_objective

        out["slo"] = (
            capo_application_signals.types.service_level_objective._deserialize_json(
                data["Slo"]
            )
        )
    else:
        raise DeserializationError("CreateServiceLevelObjectiveOutput.slo required")
    return out
