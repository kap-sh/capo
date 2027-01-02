"""Generated from Smithy shape ``com.amazonaws.ec2#FleetLaunchTemplateConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.fleet_launch_template_overrides_list_request
    import capo_ec2.types.fleet_launch_template_specification_request


class FleetLaunchTemplateConfigRequest(TypedDict, closed=True):
    launch_template_specification: NotRequired[
        "capo_ec2.types.fleet_launch_template_specification_request.FleetLaunchTemplateSpecificationRequest"
    ]
    """<p>The launch template to use. You must specify either the launch template ID or launch template name in the request. </p>"""
    overrides: NotRequired[
        "capo_ec2.types.fleet_launch_template_overrides_list_request.FleetLaunchTemplateOverridesListRequest"
    ]
    """<p>Any parameters that you specify override the same parameters in the launch template.</p> <p>For fleets of type <code>request</code> and <code>maintain</code>, a maximum of 300 items is allowed across all launch templates.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetLaunchTemplateConfigRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "launch_template_specification" in value:
        import capo_ec2.types.fleet_launch_template_specification_request

        capo_ec2.types.fleet_launch_template_specification_request._serialize_ec2_query(
            value["launch_template_specification"],
            pairs,
            f"{key_prefix}LaunchTemplateSpecification",
        )
    if "overrides" in value:
        import capo_ec2.types.fleet_launch_template_overrides_list_request

        capo_ec2.types.fleet_launch_template_overrides_list_request._serialize_ec2_query(
            value["overrides"], pairs, f"{key_prefix}Overrides"
        )


def _redact_sensitive(value: FleetLaunchTemplateConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "launch_template_specification" in value:
        import capo_ec2.types.fleet_launch_template_specification_request

        out["launch_template_specification"] = (
            capo_ec2.types.fleet_launch_template_specification_request._redact_sensitive(
                value["launch_template_specification"]
            )
        )
    return out
