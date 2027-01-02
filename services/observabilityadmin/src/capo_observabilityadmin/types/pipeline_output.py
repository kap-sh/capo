"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#PipelineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.pipeline_output_error
    import capo_observabilityadmin.types.record


class PipelineOutput(TypedDict, closed=True):
    record: NotRequired["capo_observabilityadmin.types.record.Record"]
    """<p>The processed record output from the pipeline test operation.</p>"""
    error: NotRequired[
        "capo_observabilityadmin.types.pipeline_output_error.PipelineOutputError"
    ]
    """<p>Any error that occurred during the pipeline test operation for this record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineOutput:
    out: PipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("Record") is not None:
        import capo_observabilityadmin.types.record

        out["record"] = capo_observabilityadmin.types.record._deserialize_json(
            data["Record"]
        )
    if data.get("Error") is not None:
        import capo_observabilityadmin.types.pipeline_output_error

        out["error"] = (
            capo_observabilityadmin.types.pipeline_output_error._deserialize_json(
                data["Error"]
            )
        )
    return out
