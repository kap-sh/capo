"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryKeyRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_entry_key_request

SecondaryNetworkAclEntryKeyRequestList: TypeAlias = list[
    "capo_ec2.types.secondary_network_acl_entry_key_request.SecondaryNetworkAclEntryKeyRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryKeyRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.secondary_network_acl_entry_key_request

        capo_ec2.types.secondary_network_acl_entry_key_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
