"""Generated from Smithy shape ``com.amazonaws.ec2#PacketHeaderStatementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.protocol_list
    import capo_ec2.types.value_string_list


class PacketHeaderStatementRequest(TypedDict, closed=True):
    source_addresses: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The source addresses.</p>"""
    destination_addresses: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The destination addresses.</p>"""
    source_ports: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The source ports.</p>"""
    destination_ports: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The destination ports.</p>"""
    source_prefix_lists: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The source prefix lists.</p>"""
    destination_prefix_lists: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The destination prefix lists.</p>"""
    protocols: NotRequired["capo_ec2.types.protocol_list.ProtocolList"]
    """<p>The protocols.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PacketHeaderStatementRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_addresses" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["source_addresses"], pairs, f"{key_prefix}SourceAddress"
        )
    if "destination_addresses" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["destination_addresses"], pairs, f"{key_prefix}DestinationAddress"
        )
    if "source_ports" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["source_ports"], pairs, f"{key_prefix}SourcePort"
        )
    if "destination_ports" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["destination_ports"], pairs, f"{key_prefix}DestinationPort"
        )
    if "source_prefix_lists" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["source_prefix_lists"], pairs, f"{key_prefix}SourcePrefixList"
        )
    if "destination_prefix_lists" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["destination_prefix_lists"],
            pairs,
            f"{key_prefix}DestinationPrefixList",
        )
    if "protocols" in value:
        import capo_ec2.types.protocol_list

        capo_ec2.types.protocol_list._serialize_ec2_query(
            value["protocols"], pairs, f"{key_prefix}Protocol"
        )
