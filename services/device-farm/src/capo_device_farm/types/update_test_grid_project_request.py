"""Generated from Smithy shape ``com.amazonaws.devicefarm#UpdateTestGridProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_farm_arn
    import capo_device_farm.types.resource_description
    import capo_device_farm.types.resource_name
    import capo_device_farm.types.test_grid_vpc_config


class UpdateTestGridProjectRequest(TypedDict, closed=True):
    project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn"
    """<p>ARN of the project to update.</p>"""
    name: NotRequired["capo_device_farm.types.resource_name.ResourceName"]
    """<p>Human-readable name for the project.</p>"""
    description: NotRequired[
        "capo_device_farm.types.resource_description.ResourceDescription"
    ]
    """<p>Human-readable description for the project.</p>"""
    vpc_config: NotRequired[
        "capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig"
    ]
    """<p>The VPC security groups and subnets that are attached to a project.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateTestGridProjectRequest) -> dict:
    out: dict = {}
    out["projectArn"] = value["project_arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "vpc_config" in value:
        import capo_device_farm.types.test_grid_vpc_config

        out["vpcConfig"] = (
            capo_device_farm.types.test_grid_vpc_config._serialize_aws_json_1_1(
                value["vpc_config"]
            )
        )
    return out
