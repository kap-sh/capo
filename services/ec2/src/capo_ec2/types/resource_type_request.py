"""Generated from Smithy shape ``com.amazonaws.ec2#ResourceTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.image_reference_resource_type
    import capo_ec2.types.resource_type_option_list


class ResourceTypeRequest(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_ec2.types.image_reference_resource_type.ImageReferenceResourceType"
    ]
    """<p>The resource type.</p>"""
    resource_type_options: NotRequired[
        "capo_ec2.types.resource_type_option_list.ResourceTypeOptionList"
    ]
    """<p>The options that affect the scope of the response. Valid only when <code>ResourceType</code> is <code>ec2:Instance</code> or <code>ec2:LaunchTemplate</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResourceTypeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_type" in value:
        import capo_ec2.types.image_reference_resource_type

        capo_ec2.types.image_reference_resource_type._serialize_ec2_query(
            value["resource_type"], pairs, f"{key_prefix}ResourceType"
        )
    if "resource_type_options" in value:
        import capo_ec2.types.resource_type_option_list

        capo_ec2.types.resource_type_option_list._serialize_ec2_query(
            value["resource_type_options"], pairs, f"{key_prefix}ResourceTypeOption"
        )
