"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxScalingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_environment_id
    import capo_finspace.types.kx_scaling_group_name


class GetKxScalingGroupRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.kx_environment_id.KxEnvironmentId"
    """<p>A unique identifier for the kdb environment. </p>"""
    scaling_group_name: "capo_finspace.types.kx_scaling_group_name.KxScalingGroupName"
    """<p>A unique identifier for the kdb scaling group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetKxScalingGroupRequest) -> dict:
    out: dict = {}
    return out
