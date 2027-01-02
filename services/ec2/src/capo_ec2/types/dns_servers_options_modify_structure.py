"""Generated from Smithy shape ``com.amazonaws.ec2#DnsServersOptionsModifyStructure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.value_string_list


class DnsServersOptionsModifyStructure(TypedDict, closed=True):
    custom_dns_servers: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The IPv4 address range, in CIDR notation, of the DNS servers to be used. You can specify up to two DNS servers. Ensure that the DNS servers can be reached by the clients. The specified values overwrite the existing values.</p>"""
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether DNS servers should be used. Specify <code>False</code> to delete the existing DNS servers.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DnsServersOptionsModifyStructure, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "custom_dns_servers" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["custom_dns_servers"], pairs, f"{key_prefix}CustomDnsServers"
        )
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
