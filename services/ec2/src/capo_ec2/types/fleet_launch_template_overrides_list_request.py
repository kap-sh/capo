"""Generated from Smithy shape ``com.amazonaws.ec2#FleetLaunchTemplateOverridesListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.fleet_launch_template_overrides_request

FleetLaunchTemplateOverridesListRequest: TypeAlias = list[
    "capo_ec2.types.fleet_launch_template_overrides_request.FleetLaunchTemplateOverridesRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetLaunchTemplateOverridesListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.fleet_launch_template_overrides_request

        capo_ec2.types.fleet_launch_template_overrides_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
