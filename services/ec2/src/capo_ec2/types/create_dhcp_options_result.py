"""Generated from Smithy shape ``com.amazonaws.ec2#CreateDhcpOptionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.dhcp_options


class CreateDhcpOptionsResult(TypedDict, closed=True):
    dhcp_options: NotRequired["capo_ec2.types.dhcp_options.DhcpOptions"]
    """<p>A set of DHCP options.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateDhcpOptionsResult:
    out: CreateDhcpOptionsResult = {}  # type: ignore[typeddict-item]
    child_dhcp_options = el.find("dhcpOptions")
    if child_dhcp_options is not None:
        import capo_ec2.types.dhcp_options

        out["dhcp_options"] = capo_ec2.types.dhcp_options._deserialize_ec2_query(
            child_dhcp_options
        )
    return out
