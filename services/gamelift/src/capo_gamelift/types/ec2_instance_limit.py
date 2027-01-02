"""Generated from Smithy shape ``com.amazonaws.gamelift#EC2InstanceLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.ec2_instance_type
    import capo_gamelift.types.location_string_model
    import capo_gamelift.types.whole_number


class EC2InstanceLimit(TypedDict, closed=True):
    ec2_instance_type: NotRequired[
        "capo_gamelift.types.ec2_instance_type.EC2InstanceType"
    ]
    """<p>The name of an Amazon EC2 instance type. See <a href="http://aws.amazon.com/ec2/instance-types/">Amazon Elastic Compute Cloud Instance Types</a> for detailed descriptions. </p>"""
    current_instances: NotRequired["capo_gamelift.types.whole_number.WholeNumber"]
    """<p>The number of instances for the specified type and location that are currently being used by the Amazon Web Services account. </p>"""
    instance_limit: NotRequired["capo_gamelift.types.whole_number.WholeNumber"]
    """<p>The number of instances that is allowed for the specified instance type and location.</p>"""
    location: NotRequired[
        "capo_gamelift.types.location_string_model.LocationStringModel"
    ]
    """<p>An Amazon Web Services Region code, such as <code>us-west-2</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EC2InstanceLimit:
    out: EC2InstanceLimit = {}  # type: ignore[typeddict-item]
    if data.get("EC2InstanceType") is not None:
        import capo_gamelift.types.ec2_instance_type

        out["ec2_instance_type"] = (
            capo_gamelift.types.ec2_instance_type._deserialize_aws_json_1_1(
                data["EC2InstanceType"]
            )
        )
    if data.get("CurrentInstances") is not None:
        out["current_instances"] = data["CurrentInstances"]
    if data.get("InstanceLimit") is not None:
        out["instance_limit"] = data["InstanceLimit"]
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EC2InstanceLimit:
    out: EC2InstanceLimit = {}  # type: ignore[typeddict-item]
    if data.get("EC2InstanceType") is not None:
        import capo_gamelift.types.ec2_instance_type

        out["ec2_instance_type"] = (
            capo_gamelift.types.ec2_instance_type._deserialize_cbor(
                data["EC2InstanceType"]
            )
        )
    if data.get("CurrentInstances") is not None:
        out["current_instances"] = data["CurrentInstances"]
    if data.get("InstanceLimit") is not None:
        out["instance_limit"] = data["InstanceLimit"]
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    return out
