"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#PipelineOutputError``."""

from typing_extensions import NotRequired, TypedDict


class PipelineOutputError(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The detailed error message describing what went wrong during the pipeline test operation for this record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineOutputError:
    out: PipelineOutputError = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
