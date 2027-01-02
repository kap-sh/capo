"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DeploymentPolicies``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.deployment_component_update_policy
    import capo_greengrassv2.types.deployment_configuration_validation_policy
    import capo_greengrassv2.types.deployment_failure_handling_policy


class DeploymentPolicies(TypedDict, closed=True):
    failure_handling_policy: NotRequired[
        "capo_greengrassv2.types.deployment_failure_handling_policy.DeploymentFailureHandlingPolicy"
    ]
    """<p>The failure handling policy for the configuration deployment. This policy defines what to do if the deployment fails.</p> <p>Default: <code>ROLLBACK</code> </p>"""
    component_update_policy: NotRequired[
        "capo_greengrassv2.types.deployment_component_update_policy.DeploymentComponentUpdatePolicy"
    ]
    """<p>The component update policy for the configuration deployment. This policy defines when it's safe to deploy the configuration to devices.</p>"""
    configuration_validation_policy: NotRequired[
        "capo_greengrassv2.types.deployment_configuration_validation_policy.DeploymentConfigurationValidationPolicy"
    ]
    """<p>The configuration validation policy for the configuration deployment. This policy defines how long each component has to validate its configure updates.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentPolicies) -> dict:
    out: dict = {}
    if "failure_handling_policy" in value:
        import capo_greengrassv2.types.deployment_failure_handling_policy

        out["failureHandlingPolicy"] = (
            capo_greengrassv2.types.deployment_failure_handling_policy._serialize_json(
                value["failure_handling_policy"]
            )
        )
    if "component_update_policy" in value:
        import capo_greengrassv2.types.deployment_component_update_policy

        out["componentUpdatePolicy"] = (
            capo_greengrassv2.types.deployment_component_update_policy._serialize_json(
                value["component_update_policy"]
            )
        )
    if "configuration_validation_policy" in value:
        import capo_greengrassv2.types.deployment_configuration_validation_policy

        out["configurationValidationPolicy"] = (
            capo_greengrassv2.types.deployment_configuration_validation_policy._serialize_json(
                value["configuration_validation_policy"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DeploymentPolicies:
    out: DeploymentPolicies = {}  # type: ignore[typeddict-item]
    if data.get("failureHandlingPolicy") is not None:
        import capo_greengrassv2.types.deployment_failure_handling_policy

        out["failure_handling_policy"] = (
            capo_greengrassv2.types.deployment_failure_handling_policy._deserialize_json(
                data["failureHandlingPolicy"]
            )
        )
    if data.get("componentUpdatePolicy") is not None:
        import capo_greengrassv2.types.deployment_component_update_policy

        out["component_update_policy"] = (
            capo_greengrassv2.types.deployment_component_update_policy._deserialize_json(
                data["componentUpdatePolicy"]
            )
        )
    if data.get("configurationValidationPolicy") is not None:
        import capo_greengrassv2.types.deployment_configuration_validation_policy

        out["configuration_validation_policy"] = (
            capo_greengrassv2.types.deployment_configuration_validation_policy._deserialize_json(
                data["configurationValidationPolicy"]
            )
        )
    return out
