"""Generated from Smithy shape ``com.amazonaws.b2bi#StartTransformerJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.transformer_job_id


class StartTransformerJobResponse(TypedDict, closed=True):
    transformer_job_id: "capo_b2bi.types.transformer_job_id.TransformerJobId"
    """<p>Returns the unique, system-generated identifier for a transformer run.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartTransformerJobResponse:
    out: StartTransformerJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("transformerJobId") is not None:
        out["transformer_job_id"] = data["transformerJobId"]
    else:
        out["transformer_job_id"] = ""
    return out
