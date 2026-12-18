"""Generated from Smithy shape ``com.amazonaws.bedrock#GetModelInvocationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.model_invocation_job_identifier


class GetModelInvocationJobRequest(TypedDict, closed=True):
    job_identifier: "capo_bedrock.types.model_invocation_job_identifier.ModelInvocationJobIdentifier"
    """<p>The Amazon Resource Name (ARN) of the batch inference job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetModelInvocationJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetModelInvocationJobRequest:
    out: GetModelInvocationJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobIdentifier") is not None:
        out["job_identifier"] = data["jobIdentifier"]
    else:
        out["job_identifier"] = ""
    return out
