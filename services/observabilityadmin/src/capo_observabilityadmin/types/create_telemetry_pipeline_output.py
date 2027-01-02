"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CreateTelemetryPipelineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn


class CreateTelemetryPipelineOutput(TypedDict, closed=True):
    arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the created telemetry pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTelemetryPipelineOutput:
    out: CreateTelemetryPipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
