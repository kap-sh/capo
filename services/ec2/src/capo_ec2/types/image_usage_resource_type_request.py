"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageResourceTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_resource_type_name
    import capo_ec2.types.image_usage_resource_type_option_request_list


class ImageUsageResourceTypeRequest(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_ec2.types.image_usage_resource_type_name.ImageUsageResourceTypeName"
    ]
    """<p>The resource type.</p> <p>Valid values: <code>ec2:Instance</code> | <code>ec2:LaunchTemplate</code> | <code>imagebuilder:ImageRecipe</code> | <code>imagebuilder:ContainerRecipe</code> </p>"""
    resource_type_options: NotRequired[
        "capo_ec2.types.image_usage_resource_type_option_request_list.ImageUsageResourceTypeOptionRequestList"
    ]
    """<p>The options that affect the scope of the report. Valid only when <code>ResourceType</code> is <code>ec2:LaunchTemplate</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageUsageResourceTypeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_type" in value:
        pairs.append((f"{key_prefix}ResourceType", str(value["resource_type"])))
    if "resource_type_options" in value:
        import capo_ec2.types.image_usage_resource_type_option_request_list

        capo_ec2.types.image_usage_resource_type_option_request_list._serialize_ec2_query(
            value["resource_type_options"], pairs, f"{key_prefix}ResourceTypeOption"
        )
