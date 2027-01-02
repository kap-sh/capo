"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.secondary_network_acl_entry_direction


class SecondaryNetworkAclEntryKeyRequest(TypedDict, closed=True):
    direction: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_direction.SecondaryNetworkAclEntryDirection"
    ]
    """<p>The direction of traffic that the entry applies to.</p>"""
    rule_number: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The rule number of the entry.</p> <p>Constraints: Positive integer from 1 to 32766.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryKeyRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "direction" in value:
        import capo_ec2.types.secondary_network_acl_entry_direction

        capo_ec2.types.secondary_network_acl_entry_direction._serialize_ec2_query(
            value["direction"], pairs, f"{key_prefix}Direction"
        )
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))
