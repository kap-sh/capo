"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageResourceTypeOptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_resource_type_option_values_list
    import capo_ec2.types.string


class ImageUsageResourceTypeOptionRequest(TypedDict, closed=True):
    option_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the option.</p> <p>Valid value: <code>version-depth</code> - The number of launch template versions to check.</p>"""
    option_values: NotRequired[
        "capo_ec2.types.image_usage_resource_type_option_values_list.ImageUsageResourceTypeOptionValuesList"
    ]
    """<p>A value for the specified option.</p> <p>Valid values: Integers between <code>1</code> and <code>10000</code> </p> <p>Default: <code>20</code> </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageUsageResourceTypeOptionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "option_name" in value:
        pairs.append((f"{key_prefix}OptionName", str(value["option_name"])))
    if "option_values" in value:
        import capo_ec2.types.image_usage_resource_type_option_values_list

        capo_ec2.types.image_usage_resource_type_option_values_list._serialize_ec2_query(
            value["option_values"], pairs, f"{key_prefix}OptionValue"
        )
