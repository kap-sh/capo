"""Generated from Smithy shape ``com.amazonaws.configservice#DisassociateResourceTypesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.amazon_resource_name
    import capo_config_service.types.resource_type_list


class DisassociateResourceTypesRequest(TypedDict, closed=True):
    configuration_recorder_arn: (
        "capo_config_service.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The Amazon Resource Name (ARN) of the specified configuration recorder.</p>"""
    resource_types: "capo_config_service.types.resource_type_list.ResourceTypeList"
    """<p>The list of resource types you want to remove from the recording group of the specified configuration recorder.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateResourceTypesRequest) -> dict:
    out: dict = {}
    out["ConfigurationRecorderArn"] = value["configuration_recorder_arn"]
    import capo_config_service.types.resource_type_list

    out["ResourceTypes"] = (
        capo_config_service.types.resource_type_list._serialize_aws_json_1_1(
            value["resource_types"]
        )
    )
    return out
