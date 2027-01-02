"""Generated from Smithy shape ``com.amazonaws.ec2#NewDhcpConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class NewDhcpConfiguration(TypedDict, closed=True):
    key: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of a DHCP option.</p>"""
    values: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The values for the DHCP option.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: NewDhcpConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "key" in value:
        pairs.append((f"{key_prefix}Key", str(value["key"])))
    if "values" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["values"], pairs, f"{key_prefix}Value"
        )
