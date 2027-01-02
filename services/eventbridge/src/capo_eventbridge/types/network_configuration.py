"""Generated from Smithy shape ``com.amazonaws.eventbridge#NetworkConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.aws_vpc_configuration


class NetworkConfiguration(TypedDict, closed=True):
    awsvpc_configuration: NotRequired[
        "capo_eventbridge.types.aws_vpc_configuration.AwsVpcConfiguration"
    ]
    """<p>Use this structure to specify the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the <code>awsvpc</code> network mode.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkConfiguration) -> dict:
    out: dict = {}
    if "awsvpc_configuration" in value:
        import capo_eventbridge.types.aws_vpc_configuration

        out["awsvpcConfiguration"] = (
            capo_eventbridge.types.aws_vpc_configuration._serialize_aws_json_1_1(
                value["awsvpc_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> NetworkConfiguration:
    out: NetworkConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("awsvpcConfiguration") is not None:
        import capo_eventbridge.types.aws_vpc_configuration

        out["awsvpc_configuration"] = (
            capo_eventbridge.types.aws_vpc_configuration._deserialize_aws_json_1_1(
                data["awsvpcConfiguration"]
            )
        )
    return out
