"""Generated from Smithy shape ``com.amazonaws.batch#DeregisterJobDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class DeregisterJobDefinitionRequest(TypedDict, closed=True):
    job_definition: NotRequired["capo_batch.types.string.String"]
    """<p>The name and revision (<code>name:revision</code>) or full Amazon Resource Name (ARN) of the job definition to deregister.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeregisterJobDefinitionRequest) -> dict:
    out: dict = {}
    if "job_definition" in value:
        out["jobDefinition"] = value["job_definition"]
    return out
