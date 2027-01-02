"""Generated from Smithy shape ``com.amazonaws.ec2#FleetLaunchTemplateConfigListRequest``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.fleet_launch_template_config_request

FleetLaunchTemplateConfigListRequest: TypeAlias = list[
    "capo_ec2.types.fleet_launch_template_config_request.FleetLaunchTemplateConfigRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetLaunchTemplateConfigListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.fleet_launch_template_config_request

        capo_ec2.types.fleet_launch_template_config_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _redact_sensitive(value: FleetLaunchTemplateConfigListRequest) -> list[Any]:
    import capo_ec2.types.fleet_launch_template_config_request

    return [
        capo_ec2.types.fleet_launch_template_config_request._redact_sensitive(item)
        for item in value
    ]
