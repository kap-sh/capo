"""Generated from Smithy shape ``com.amazonaws.codedeploy#GreenFleetProvisioningOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.green_fleet_provisioning_action


class GreenFleetProvisioningOption(TypedDict, closed=True):
    action: NotRequired[
        "capo_codedeploy.types.green_fleet_provisioning_action.GreenFleetProvisioningAction"
    ]
    """<p>The method used to add instances to a replacement environment.</p> <ul> <li> <p> <code>DISCOVER_EXISTING</code>: Use instances that already exist or will be created manually.</p> </li> <li> <p> <code>COPY_AUTO_SCALING_GROUP</code>: Use settings from a specified Auto Scaling group to define and create instances in a new Auto Scaling group.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GreenFleetProvisioningOption) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_codedeploy.types.green_fleet_provisioning_action

        out["action"] = (
            capo_codedeploy.types.green_fleet_provisioning_action._serialize_aws_json_1_1(
                value["action"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GreenFleetProvisioningOption:
    out: GreenFleetProvisioningOption = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_codedeploy.types.green_fleet_provisioning_action

        out["action"] = (
            capo_codedeploy.types.green_fleet_provisioning_action._deserialize_aws_json_1_1(
                data["action"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GreenFleetProvisioningOption) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_codedeploy.types.green_fleet_provisioning_action

        out["action"] = (
            capo_codedeploy.types.green_fleet_provisioning_action._serialize_cbor(
                value["action"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> GreenFleetProvisioningOption:
    out: GreenFleetProvisioningOption = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_codedeploy.types.green_fleet_provisioning_action

        out["action"] = (
            capo_codedeploy.types.green_fleet_provisioning_action._deserialize_cbor(
                data["action"]
            )
        )
    return out
