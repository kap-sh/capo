"""Generated from Smithy shape ``com.amazonaws.b2bi#GetTransformerJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.transformer_id
    import capo_b2bi.types.transformer_job_id


class GetTransformerJobRequest(TypedDict, closed=True):
    transformer_job_id: "capo_b2bi.types.transformer_job_id.TransformerJobId"
    """<p>Specifies the unique, system-generated identifier for a transformer run.</p>"""
    transformer_id: "capo_b2bi.types.transformer_id.TransformerId"
    """<p>Specifies the system-assigned unique identifier for the transformer.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetTransformerJobRequest) -> dict:
    out: dict = {}
    out["transformerJobId"] = value["transformer_job_id"]
    out["transformerId"] = value["transformer_id"]
    return out
