"""Generated from Smithy shape ``com.amazonaws.vpclattice#UpdateTargetGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.health_check_config
    import capo_vpc_lattice.types.target_group_identifier


class UpdateTargetGroupRequest(TypedDict, closed=True):
    target_group_identifier: (
        "capo_vpc_lattice.types.target_group_identifier.TargetGroupIdentifier"
    )
    """<p>The ID or ARN of the target group.</p>"""
    health_check: "capo_vpc_lattice.types.health_check_config.HealthCheckConfig"
    """<p>The health check configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTargetGroupRequest) -> dict:
    out: dict = {}
    import capo_vpc_lattice.types.health_check_config

    out["healthCheck"] = capo_vpc_lattice.types.health_check_config._serialize_json(
        value["health_check"]
    )
    return out
