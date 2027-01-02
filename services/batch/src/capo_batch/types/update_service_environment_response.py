"""Generated from Smithy shape ``com.amazonaws.batch#UpdateServiceEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class UpdateServiceEnvironmentResponse(TypedDict, closed=True):
    service_environment_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the service environment that was updated.</p>"""
    service_environment_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the service environment that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateServiceEnvironmentResponse:
    out: UpdateServiceEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceEnvironmentName") is not None:
        out["service_environment_name"] = data["serviceEnvironmentName"]
    if data.get("serviceEnvironmentArn") is not None:
        out["service_environment_arn"] = data["serviceEnvironmentArn"]
    return out
