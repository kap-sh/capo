"""Generated from Smithy shape ``com.amazonaws.batch#UpdateServiceEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.capacity_limits
    import capo_batch.types.service_environment_state
    import capo_batch.types.string


class UpdateServiceEnvironmentRequest(TypedDict, closed=True):
    service_environment: NotRequired["capo_batch.types.string.String"]
    """<p>The name or ARN of the service environment to update.</p>"""
    state: NotRequired[
        "capo_batch.types.service_environment_state.ServiceEnvironmentState"
    ]
    """<p>The state of the service environment. </p>"""
    capacity_limits: NotRequired["capo_batch.types.capacity_limits.CapacityLimits"]
    """<p>The capacity limits for the service environment. This defines the maximum resources that can be used by service jobs in this environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateServiceEnvironmentRequest) -> dict:
    out: dict = {}
    if "service_environment" in value:
        out["serviceEnvironment"] = value["service_environment"]
    if "state" in value:
        import capo_batch.types.service_environment_state

        out["state"] = capo_batch.types.service_environment_state._serialize_json(
            value["state"]
        )
    if "capacity_limits" in value:
        import capo_batch.types.capacity_limits

        out["capacityLimits"] = capo_batch.types.capacity_limits._serialize_json(
            value["capacity_limits"]
        )
    return out
