"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateTestGridProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.resource_description
    import capo_device_farm.types.resource_name
    import capo_device_farm.types.test_grid_vpc_config


class CreateTestGridProjectRequest(TypedDict, closed=True):
    name: "capo_device_farm.types.resource_name.ResourceName"
    """<p>Human-readable name of the Selenium testing project.</p>"""
    description: NotRequired[
        "capo_device_farm.types.resource_description.ResourceDescription"
    ]
    """<p>Human-readable description of the project.</p>"""
    vpc_config: NotRequired[
        "capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig"
    ]
    """<p>The VPC security groups and subnets that are attached to a project.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTestGridProjectRequest) -> dict:
    out: dict = {}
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
