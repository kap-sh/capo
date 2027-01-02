"""Generated from Smithy shape ``com.amazonaws.ec2#ResourceTypeOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.image_reference_option_name
    import capo_ec2.types.resource_type_option_values_list


class ResourceTypeOption(TypedDict, closed=True):
    option_name: NotRequired[
        "capo_ec2.types.image_reference_option_name.ImageReferenceOptionName"
    ]
    """<p>The name of the option.</p> <ul> <li> <p>For <code>ec2:Instance</code>:</p> <p>Specify <code>state-name</code> - The current state of the EC2 instance.</p> </li> <li> <p>For <code>ec2:LaunchTemplate</code>:</p> <p>Specify <code>version-depth</code> - The number of launch template versions to check, starting from the most recent version.</p> </li> </ul>"""
    option_values: NotRequired[
        "capo_ec2.types.resource_type_option_values_list.ResourceTypeOptionValuesList"
    ]
    """<p>A value for the specified option.</p> <ul> <li> <p>For <code>state-name</code>:</p> <ul> <li> <p>Valid values: <code>pending</code> | <code>running</code> | <code>shutting-down</code> | <code>terminated</code> | <code>stopping</code> | <code>stopped</code> </p> </li> <li> <p>Default: All states</p> </li> </ul> </li> <li> <p>For <code>version-depth</code>:</p> <ul> <li> <p>Valid values: Integers between <code>1</code> and <code>10000</code> </p> </li> <li> <p>Default: <code>10</code> </p> </li> </ul> </li> </ul>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResourceTypeOption, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "option_name" in value:
        import capo_ec2.types.image_reference_option_name

        capo_ec2.types.image_reference_option_name._serialize_ec2_query(
            value["option_name"], pairs, f"{key_prefix}OptionName"
        )
    if "option_values" in value:
        import capo_ec2.types.resource_type_option_values_list

        capo_ec2.types.resource_type_option_values_list._serialize_ec2_query(
            value["option_values"], pairs, f"{key_prefix}OptionValue"
        )
