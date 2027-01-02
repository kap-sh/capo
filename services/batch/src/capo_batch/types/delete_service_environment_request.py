"""Generated from Smithy shape ``com.amazonaws.batch#DeleteServiceEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class DeleteServiceEnvironmentRequest(TypedDict, closed=True):
    service_environment: NotRequired["capo_batch.types.string.String"]
    """<p>The name or ARN of the service environment to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteServiceEnvironmentRequest) -> dict:
    out: dict = {}
    if "service_environment" in value:
        out["serviceEnvironment"] = value["service_environment"]
    return out
