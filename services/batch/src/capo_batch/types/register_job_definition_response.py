"""Generated from Smithy shape ``com.amazonaws.batch#RegisterJobDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.string


class RegisterJobDefinitionResponse(TypedDict, closed=True):
    job_definition_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the job definition.</p>"""
    job_definition_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the job definition.</p>"""
    revision: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The revision of the job definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterJobDefinitionResponse:
    out: RegisterJobDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobDefinitionName") is not None:
        out["job_definition_name"] = data["jobDefinitionName"]
    if data.get("jobDefinitionArn") is not None:
        out["job_definition_arn"] = data["jobDefinitionArn"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
