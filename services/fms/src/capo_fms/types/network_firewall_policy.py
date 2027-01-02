"""Generated from Smithy shape ``com.amazonaws.fms#NetworkFirewallPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.firewall_deployment_model


class NetworkFirewallPolicy(TypedDict, closed=True):
    firewall_deployment_model: NotRequired[
        "capo_fms.types.firewall_deployment_model.FirewallDeploymentModel"
    ]
    """<p>Defines the deployment model to use for the firewall policy. To use a distributed model, set <a href="https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html">PolicyOption</a> to <code>NULL</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkFirewallPolicy) -> dict:
    out: dict = {}
    if "firewall_deployment_model" in value:
        import capo_fms.types.firewall_deployment_model

        out["FirewallDeploymentModel"] = (
            capo_fms.types.firewall_deployment_model._serialize_aws_json_1_1(
                value["firewall_deployment_model"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> NetworkFirewallPolicy:
    out: NetworkFirewallPolicy = {}  # type: ignore[typeddict-item]
    if data.get("FirewallDeploymentModel") is not None:
        import capo_fms.types.firewall_deployment_model

        out["firewall_deployment_model"] = (
            capo_fms.types.firewall_deployment_model._deserialize_aws_json_1_1(
                data["FirewallDeploymentModel"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NetworkFirewallPolicy) -> dict:
    out: dict = {}
    if "firewall_deployment_model" in value:
        import capo_fms.types.firewall_deployment_model

        out["FirewallDeploymentModel"] = (
            capo_fms.types.firewall_deployment_model._serialize_cbor(
                value["firewall_deployment_model"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> NetworkFirewallPolicy:
    out: NetworkFirewallPolicy = {}  # type: ignore[typeddict-item]
    if data.get("FirewallDeploymentModel") is not None:
        import capo_fms.types.firewall_deployment_model

        out["firewall_deployment_model"] = (
            capo_fms.types.firewall_deployment_model._deserialize_cbor(
                data["FirewallDeploymentModel"]
            )
        )
    return out
