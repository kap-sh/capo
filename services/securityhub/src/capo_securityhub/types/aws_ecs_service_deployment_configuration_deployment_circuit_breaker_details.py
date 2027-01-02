"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean


class AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails(
    TypedDict, closed=True
):
    enable: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to enable the deployment circuit breaker logic for the service.</p>"""
    rollback: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to roll back the service if a service deployment fails. If rollback is enabled, when a service deployment fails, the service is rolled back to the last deployment that completed successfully.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails,
) -> dict:
    out: dict = {}
    if "enable" in value:
        out["Enable"] = value["enable"]
    if "rollback" in value:
        out["Rollback"] = value["rollback"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails:
    out: AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enable") is not None:
        out["enable"] = data["Enable"]
    if data.get("Rollback") is not None:
        out["rollback"] = data["Rollback"]
    return out
