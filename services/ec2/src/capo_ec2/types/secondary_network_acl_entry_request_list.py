"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_entry_request

SecondaryNetworkAclEntryRequestList: TypeAlias = list[
    "capo_ec2.types.secondary_network_acl_entry_request.SecondaryNetworkAclEntryRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.secondary_network_acl_entry_request

        capo_ec2.types.secondary_network_acl_entry_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
