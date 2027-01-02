"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ExtractionJob``."""

from typing_extensions import TypedDict


class ExtractionJob(TypedDict, closed=True):
    job_id: "str"
    """<p>The unique identifier of the extraction job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExtractionJob) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
