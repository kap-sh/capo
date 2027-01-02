"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentBlueprintConfigurationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.domain_id
    import capo_datazone.types.enabled_region_list
    import capo_datazone.types.environment_blueprint_id
    import capo_datazone.types.policy_arn
    import capo_datazone.types.provisioning_configuration_list
    import capo_datazone.types.regional_parameter_map
    import capo_datazone.types.resource_configurations
    import capo_datazone.types.role_arn


class EnvironmentBlueprintConfigurationItem(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which an environment blueprint exists.</p>"""
    environment_blueprint_id: (
        "capo_datazone.types.environment_blueprint_id.EnvironmentBlueprintId"
    )
    """<p>The identifier of the environment blueprint.</p>"""
    provisioning_role_arn: NotRequired["capo_datazone.types.role_arn.RoleArn"]
    """<p>The ARN of the provisioning role specified in the environment blueprint configuration.</p>"""
    environment_role_permission_boundary: NotRequired[
        "capo_datazone.types.policy_arn.PolicyArn"
    ]
    """<p>The environment role permission boundary.</p>"""
    manage_access_role_arn: NotRequired["capo_datazone.types.role_arn.RoleArn"]
    """<p>The ARN of the manage access role specified in the environment blueprint configuration.</p>"""
    enabled_regions: NotRequired[
        "capo_datazone.types.enabled_region_list.EnabledRegionList"
    ]
    """<p>The enabled Amazon Web Services Regions specified in a blueprint configuration.</p>"""
    regional_parameters: NotRequired[
        "capo_datazone.types.regional_parameter_map.RegionalParameterMap"
    ]
    """<p>The regional parameters of the environment blueprint.</p>"""
    allow_user_provided_configurations: NotRequired["bool"]
    """<p>Specifies whether user-provided resource configurations are allowed for the environment blueprint.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when an environment blueprint was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the environment blueprint was updated.</p>"""
    resource_configurations: NotRequired[
        "capo_datazone.types.resource_configurations.ResourceConfigurations"
    ]
    """<p>The resource configurations of the environment blueprint.</p>"""
    provisioning_configurations: NotRequired[
        "capo_datazone.types.provisioning_configuration_list.ProvisioningConfigurationList"
    ]
    """<p>The provisioning configuration of a blueprint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentBlueprintConfigurationItem:
    out: EnvironmentBlueprintConfigurationItem = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("environmentBlueprintId") is not None:
        out["environment_blueprint_id"] = data["environmentBlueprintId"]
    else:
        out["environment_blueprint_id"] = ""
    if data.get("provisioningRoleArn") is not None:
        out["provisioning_role_arn"] = data["provisioningRoleArn"]
    if data.get("environmentRolePermissionBoundary") is not None:
        out["environment_role_permission_boundary"] = data[
            "environmentRolePermissionBoundary"
        ]
    if data.get("manageAccessRoleArn") is not None:
        out["manage_access_role_arn"] = data["manageAccessRoleArn"]
    if data.get("enabledRegions") is not None:
        import capo_datazone.types.enabled_region_list

        out["enabled_regions"] = (
            capo_datazone.types.enabled_region_list._deserialize_json(
                data["enabledRegions"]
            )
        )
    if data.get("regionalParameters") is not None:
        import capo_datazone.types.regional_parameter_map

        out["regional_parameters"] = (
            capo_datazone.types.regional_parameter_map._deserialize_json(
                data["regionalParameters"]
            )
        )
    if data.get("allowUserProvidedConfigurations") is not None:
        out["allow_user_provided_configurations"] = data[
            "allowUserProvidedConfigurations"
        ]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    if data.get("resourceConfigurations") is not None:
        import capo_datazone.types.resource_configurations

        out["resource_configurations"] = (
            capo_datazone.types.resource_configurations._deserialize_json(
                data["resourceConfigurations"]
            )
        )
    if data.get("provisioningConfigurations") is not None:
        import capo_datazone.types.provisioning_configuration_list

        out["provisioning_configurations"] = (
            capo_datazone.types.provisioning_configuration_list._deserialize_json(
                data["provisioningConfigurations"]
            )
        )
    return out
