"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetMLDataProcessingJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.ml_resource_definition


class GetMLDataProcessingJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>Status of the data processing job.</p>"""
    id: NotRequired["str"]
    """<p>The unique identifier of this data-processing job.</p>"""
    processing_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>Definition of the data processing job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMLDataProcessingJobOutput:
    out: GetMLDataProcessingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("processingJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["processing_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["processingJob"]
            )
        )
    return out
