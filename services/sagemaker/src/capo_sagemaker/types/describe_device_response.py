"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_arn
    import capo_sagemaker.types.device_description
    import capo_sagemaker.types.edge_models
    import capo_sagemaker.types.edge_version
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.thing_name
    import capo_sagemaker.types.timestamp


class DescribeDeviceResponse(TypedDict, closed=True):
    device_arn: NotRequired["capo_sagemaker.types.device_arn.DeviceArn"]
    """<p>The Amazon Resource Name (ARN) of the device.</p>"""
    device_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The unique identifier of the device.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.device_description.DeviceDescription"
    ]
    """<p>A description of the device.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the fleet the device belongs to.</p>"""
    iot_thing_name: NotRequired["capo_sagemaker.types.thing_name.ThingName"]
    """<p>The Amazon Web Services Internet of Things (IoT) object thing name associated with the device.</p>"""
    registration_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of the last registration or de-reregistration.</p>"""
    latest_heartbeat: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last heartbeat received from the device.</p>"""
    models: NotRequired["capo_sagemaker.types.edge_models.EdgeModels"]
    """<p>Models on the device.</p>"""
    max_models: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The maximum number of models.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The response from the last list when returning a list large enough to need tokening.</p>"""
    agent_version: NotRequired["capo_sagemaker.types.edge_version.EdgeVersion"]
    """<p>Edge Manager agent version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDeviceResponse:
    out: DescribeDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceArn") is not None:
        out["device_arn"] = data["DeviceArn"]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("IotThingName") is not None:
        out["iot_thing_name"] = data["IotThingName"]
    if data.get("RegistrationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["registration_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["RegistrationTime"]
            )
        )
    if data.get("LatestHeartbeat") is not None:
        import capo_sagemaker.types.timestamp

        out["latest_heartbeat"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LatestHeartbeat"]
            )
        )
    if data.get("Models") is not None:
        import capo_sagemaker.types.edge_models

        out["models"] = capo_sagemaker.types.edge_models._deserialize_aws_json_1_1(
            data["Models"]
        )
    if data.get("MaxModels") is not None:
        out["max_models"] = data["MaxModels"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AgentVersion") is not None:
        out["agent_version"] = data["AgentVersion"]
    return out
