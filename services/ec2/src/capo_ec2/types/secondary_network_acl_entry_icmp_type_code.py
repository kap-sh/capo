"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryIcmpTypeCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer


class SecondaryNetworkAclEntryIcmpTypeCode(TypedDict, closed=True):
    code: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The ICMP code. <code>-1</code> indicates all codes for the ICMP type.</p>"""
    type: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The ICMP type. <code>-1</code> indicates all types.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclEntryIcmpTypeCode,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "code" in value:
        pairs.append((f"{key_prefix}Code", str(value["code"])))
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryIcmpTypeCode:
    out: SecondaryNetworkAclEntryIcmpTypeCode = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        out["code"] = int(child_code.text or "")
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = int(child_type.text or "")
    return out
