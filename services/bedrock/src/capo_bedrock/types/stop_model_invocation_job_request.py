"""Generated from Smithy shape ``com.amazonaws.bedrock#StopModelInvocationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.model_invocation_job_identifier


class StopModelInvocationJobRequest(TypedDict, closed=True):
    job_identifier: "capo_bedrock.types.model_invocation_job_identifier.ModelInvocationJobIdentifier"
    """<p>The Amazon Resource Name (ARN) of the batch inference job to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopModelInvocationJobRequest) -> dict:
    out: dict = {}
    return out
