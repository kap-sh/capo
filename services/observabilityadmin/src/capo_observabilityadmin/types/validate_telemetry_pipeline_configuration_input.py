"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ValidateTelemetryPipelineConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_pipeline_configuration


class ValidateTelemetryPipelineConfigurationInput(TypedDict, closed=True):
    configuration: "capo_observabilityadmin.types.telemetry_pipeline_configuration.TelemetryPipelineConfiguration"
    """<p>The pipeline configuration to validate for syntax and compatibility.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ValidateTelemetryPipelineConfigurationInput) -> dict:
    out: dict = {}
    import capo_observabilityadmin.types.telemetry_pipeline_configuration

    out["Configuration"] = (
        capo_observabilityadmin.types.telemetry_pipeline_configuration._serialize_json(
            value["configuration"]
        )
    )
    return out
