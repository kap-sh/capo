"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryPortRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer

SecondaryNetworkAclEntryPortRange = TypedDict(
    "SecondaryNetworkAclEntryPortRange",
    {
        "from": NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"],
        "to": NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryPortRange:
    out: SecondaryNetworkAclEntryPortRange = {}  # type: ignore[typeddict-item]
    child_from = el.find("from")
    if child_from is not None:
        out["from"] = int(child_from.text or "")
    child_to = el.find("to")
    if child_to is not None:
        out["to"] = int(child_to.text or "")
    return out
