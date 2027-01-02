"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateServiceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.associated_system_list
    import capo_resiliencehubv2.types.dependency_discovery_input
    import capo_resiliencehubv2.types.dev_ops_agent_configuration
    import capo_resiliencehubv2.types.long_description
    import capo_resiliencehubv2.types.permission_model
    import capo_resiliencehubv2.types.region_list
    import capo_resiliencehubv2.types.service_report_configuration


class UpdateServiceRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    description: NotRequired[
        "capo_resiliencehubv2.types.long_description.LongDescription"
    ]
    associated_systems: NotRequired[
        "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
    ]
    """<p>The updated systems to associate with the service.</p>"""
    policy_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    regions: NotRequired["capo_resiliencehubv2.types.region_list.RegionList"]
    """<p>The updated AWS Regions where the service operates.</p>"""
    permission_model: NotRequired[
        "capo_resiliencehubv2.types.permission_model.PermissionModel"
    ]
    """<p>The updated permission model for the service.</p>"""
    dependency_discovery: NotRequired[
        "capo_resiliencehubv2.types.dependency_discovery_input.DependencyDiscoveryInput"
    ]
    report_configuration: NotRequired[
        "capo_resiliencehubv2.types.service_report_configuration.ServiceReportConfiguration"
    ]
    dev_ops_agent_configuration: NotRequired[
        "capo_resiliencehubv2.types.dev_ops_agent_configuration.DevOpsAgentConfiguration"
    ]
    """<p>The optional DevOps Agent integration configuration to set, replace, or disconnect for the service. If you omit this field, the existing DevOps Agent linkage stays unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateServiceRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "associated_systems" in value:
        import capo_resiliencehubv2.types.associated_system_list

        out["associatedSystems"] = (
            capo_resiliencehubv2.types.associated_system_list._serialize_json(
                value["associated_systems"]
            )
        )
    if "policy_arn" in value:
        out["policyArn"] = value["policy_arn"]
    if "regions" in value:
        import capo_resiliencehubv2.types.region_list

        out["regions"] = capo_resiliencehubv2.types.region_list._serialize_json(
            value["regions"]
        )
    if "permission_model" in value:
        import capo_resiliencehubv2.types.permission_model

        out["permissionModel"] = (
            capo_resiliencehubv2.types.permission_model._serialize_json(
                value["permission_model"]
            )
        )
    if "dependency_discovery" in value:
        import capo_resiliencehubv2.types.dependency_discovery_input

        out["dependencyDiscovery"] = (
            capo_resiliencehubv2.types.dependency_discovery_input._serialize_json(
                value["dependency_discovery"]
            )
        )
    if "report_configuration" in value:
        import capo_resiliencehubv2.types.service_report_configuration

        out["reportConfiguration"] = (
            capo_resiliencehubv2.types.service_report_configuration._serialize_json(
                value["report_configuration"]
            )
        )
    if "dev_ops_agent_configuration" in value:
        import capo_resiliencehubv2.types.dev_ops_agent_configuration

        out["devOpsAgentConfiguration"] = (
            capo_resiliencehubv2.types.dev_ops_agent_configuration._serialize_json(
                value["dev_ops_agent_configuration"]
            )
        )
    return out
