"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryPortRangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer

SecondaryNetworkAclEntryPortRangeRequest = TypedDict(
    "SecondaryNetworkAclEntryPortRangeRequest",
    {
        "from": NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"],
        "to": NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclEntryPortRangeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "from" in value:
        pairs.append((f"{key_prefix}From", str(value["from"])))
    if "to" in value:
        pairs.append((f"{key_prefix}To", str(value["to"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryPortRangeRequest:
    out: SecondaryNetworkAclEntryPortRangeRequest = {}  # type: ignore[typeddict-item]
    child_from = el.find("From")
    if child_from is not None:
        out["from"] = int(child_from.text or "")
    child_to = el.find("To")
    if child_to is not None:
        out["to"] = int(child_to.text or "")
    return out
