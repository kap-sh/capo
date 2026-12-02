"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
    value: SecondaryNetworkAclEntryKeyRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "direction" in value:
        import capo_ec2.types.secondary_network_acl_entry_direction

        capo_ec2.types.secondary_network_acl_entry_direction.serialize_ec2_query(
            value["direction"], pairs, f"{key_prefix}Direction"
        )
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryKeyRequest:
    out: SecondaryNetworkAclEntryKeyRequest = {}  # type: ignore[typeddict-item]
    child_direction = el.find("Direction")
    if child_direction is not None:
        import capo_ec2.types.secondary_network_acl_entry_direction

        out["direction"] = (
            capo_ec2.types.secondary_network_acl_entry_direction.deserialize_ec2_query(
                child_direction
            )
        )
    child_rule_number = el.find("RuleNumber")
    if child_rule_number is not None:
        out["rule_number"] = int(child_rule_number.text or "")
    return out
