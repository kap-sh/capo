"""Generated from Smithy shape ``com.amazonaws.ecs#NetworkConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.aws_vpc_configuration


class NetworkConfiguration(TypedDict, closed=True):
    awsvpc_configuration: NotRequired[
        "capo_ecs.types.aws_vpc_configuration.AwsVpcConfiguration"
    ]
    """<p>The VPC subnets and security groups that are associated with a task.</p> <note> <p>All specified subnets and security groups must be from the same VPC.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkConfiguration) -> dict:
    out: dict = {}
    if "awsvpc_configuration" in value:
        import capo_ecs.types.aws_vpc_configuration

        out["awsvpcConfiguration"] = (
            capo_ecs.types.aws_vpc_configuration._serialize_aws_json_1_1(
                value["awsvpc_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> NetworkConfiguration:
    out: NetworkConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("awsvpcConfiguration") is not None:
        import capo_ecs.types.aws_vpc_configuration

        out["awsvpc_configuration"] = (
            capo_ecs.types.aws_vpc_configuration._deserialize_aws_json_1_1(
                data["awsvpcConfiguration"]
            )
        )
    return out
