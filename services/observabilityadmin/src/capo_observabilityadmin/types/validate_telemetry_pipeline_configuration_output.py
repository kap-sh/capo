"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ValidateTelemetryPipelineConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.validation_errors


class ValidateTelemetryPipelineConfigurationOutput(TypedDict, closed=True):
    errors: NotRequired[
        "capo_observabilityadmin.types.validation_errors.ValidationErrors"
    ]
    """<p>A list of validation errors found in the pipeline configuration, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidateTelemetryPipelineConfigurationOutput:
    out: ValidateTelemetryPipelineConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_observabilityadmin.types.validation_errors

        out["errors"] = (
            capo_observabilityadmin.types.validation_errors._deserialize_json(
                data["Errors"]
            )
        )
    return out
