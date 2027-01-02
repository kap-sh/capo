"""Generated from Smithy shape ``com.amazonaws.ec2#CreateSecondaryNetworkAclEntriesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_entry_list


class CreateSecondaryNetworkAclEntriesResult(TypedDict, closed=True):
    secondary_network_acl_entries: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_list.SecondaryNetworkAclEntryList"
    ]
    """<p>Information about the entries that were created.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateSecondaryNetworkAclEntriesResult:
    out: CreateSecondaryNetworkAclEntriesResult = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_entries = el.find("secondaryNetworkAclEntrySet")
    if child_secondary_network_acl_entries is not None:
        import capo_ec2.types.secondary_network_acl_entry_list

        out["secondary_network_acl_entries"] = (
            capo_ec2.types.secondary_network_acl_entry_list._deserialize_ec2_query(
                child_secondary_network_acl_entries
            )
        )
    return out
