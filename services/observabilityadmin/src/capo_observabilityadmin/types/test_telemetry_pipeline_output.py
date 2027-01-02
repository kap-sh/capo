"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TestTelemetryPipelineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.pipeline_outputs


class TestTelemetryPipelineOutput(TypedDict, closed=True):
    results: NotRequired[
        "capo_observabilityadmin.types.pipeline_outputs.PipelineOutputs"
    ]
    """<p>The results of processing the test records through the pipeline configuration, including any outputs or errors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestTelemetryPipelineOutput:
    out: TestTelemetryPipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_observabilityadmin.types.pipeline_outputs

        out["results"] = (
            capo_observabilityadmin.types.pipeline_outputs._deserialize_json(
                data["Results"]
            )
        )
    return out
