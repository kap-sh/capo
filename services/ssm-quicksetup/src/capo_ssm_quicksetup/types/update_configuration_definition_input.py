"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#UpdateConfigurationDefinitionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_parameters_map
    import capo_ssm_quicksetup.types.iam_role_arn


class UpdateConfigurationDefinitionInput(TypedDict, closed=True):
    manager_arn: "str"
    """<p>The ARN of the configuration manager associated with the definition to update.</p>"""
    id: "str"
    """<p>The ID of the configuration definition you want to update.</p>"""
    type_version: NotRequired["str"]
    """<p>The version of the Quick Setup type to use.</p>"""
    parameters: NotRequired[
        "capo_ssm_quicksetup.types.configuration_parameters_map.ConfigurationParametersMap"
    ]
    """<p>The parameters for the configuration definition type.</p>"""
    local_deployment_execution_role_name: NotRequired["str"]
    """<p>The name of the IAM role used to deploy local configurations.</p>"""
    local_deployment_administration_role_arn: NotRequired[
        "capo_ssm_quicksetup.types.iam_role_arn.IAMRoleArn"
    ]
    """<p>The ARN of the IAM role used to administrate local configuration deployments.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateConfigurationDefinitionInput) -> dict:
    out: dict = {}
    if "type_version" in value:
        out["TypeVersion"] = value["type_version"]
    if "parameters" in value:
        import capo_ssm_quicksetup.types.configuration_parameters_map

        out["Parameters"] = (
            capo_ssm_quicksetup.types.configuration_parameters_map._serialize_json(
                value["parameters"]
            )
        )
    if "local_deployment_execution_role_name" in value:
        out["LocalDeploymentExecutionRoleName"] = value[
            "local_deployment_execution_role_name"
        ]
    if "local_deployment_administration_role_arn" in value:
        out["LocalDeploymentAdministrationRoleArn"] = value[
            "local_deployment_administration_role_arn"
        ]
    return out
