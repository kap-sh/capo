"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridProject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.date_time
    import capo_device_farm.types.device_farm_arn
    import capo_device_farm.types.string
    import capo_device_farm.types.test_grid_vpc_config


class TestGridProject(TypedDict, closed=True):
    arn: NotRequired["capo_device_farm.types.device_farm_arn.DeviceFarmArn"]
    """<p>The ARN for the project.</p>"""
    name: NotRequired["capo_device_farm.types.string.String"]
    """<p>A human-readable name for the project.</p>"""
    description: NotRequired["capo_device_farm.types.string.String"]
    """<p>A human-readable description for the project.</p>"""
    vpc_config: NotRequired[
        "capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig"
    ]
    """<p>The VPC security groups and subnets that are attached to a project.</p>"""
    created: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>When the project was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestGridProject:
    out: TestGridProject = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("vpcConfig") is not None:
        import capo_device_farm.types.test_grid_vpc_config

        out["vpc_config"] = (
            capo_device_farm.types.test_grid_vpc_config._deserialize_aws_json_1_1(
                data["vpcConfig"]
            )
        )
    if data.get("created") is not None:
        import capo_device_farm.types.date_time

        out["created"] = capo_device_farm.types.date_time._deserialize_aws_json_1_1(
            data["created"]
        )
    return out
