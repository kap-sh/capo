"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryPortRangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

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
def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryPortRangeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "from" in value:
        pairs.append((f"{key_prefix}From", str(value["from"])))
    if "to" in value:
        pairs.append((f"{key_prefix}To", str(value["to"])))
