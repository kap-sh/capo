"""Generated from Smithy shape ``com.amazonaws.signer#DescribeSigningJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_signer.types.job_id


class DescribeSigningJobRequest(TypedDict, closed=True):
    job_id: "capo_signer.types.job_id.JobId"
    """<p>The ID of the signing job on input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSigningJobRequest) -> dict:
    out: dict = {}
    return out
