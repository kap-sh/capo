"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetTelemetryPipelineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_pipeline


class GetTelemetryPipelineOutput(TypedDict, closed=True):
    pipeline: NotRequired[
        "capo_observabilityadmin.types.telemetry_pipeline.TelemetryPipeline"
    ]
    """<p>The complete telemetry pipeline resource information, including configuration, status, and metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTelemetryPipelineOutput:
    out: GetTelemetryPipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("Pipeline") is not None:
        import capo_observabilityadmin.types.telemetry_pipeline

        out["pipeline"] = (
            capo_observabilityadmin.types.telemetry_pipeline._deserialize_json(
                data["Pipeline"]
            )
        )
    return out
