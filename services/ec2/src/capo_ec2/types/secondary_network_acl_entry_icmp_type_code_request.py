"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryIcmpTypeCodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer


class SecondaryNetworkAclEntryIcmpTypeCodeRequest(TypedDict, closed=True):
    code: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The ICMP code. Specify <code>-1</code> for all codes for the ICMP type, or a code from 0 to 255. <code>Code</code> is required when you specify <code>IcmpTypeCode</code>.</p>"""
    type: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The ICMP type. Specify <code>-1</code> for all types, or a type from 0 to 255. <code>Type</code> is required when you specify <code>IcmpTypeCode</code>.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclEntryIcmpTypeCodeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "code" in value:
        pairs.append((f"{key_prefix}Code", str(value["code"])))
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryIcmpTypeCodeRequest:
    out: SecondaryNetworkAclEntryIcmpTypeCodeRequest = {}  # type: ignore[typeddict-item]
    child_code = el.find("Code")
    if child_code is not None:
        out["code"] = int(child_code.text or "")
    child_type = el.find("Type")
    if child_type is not None:
        out["type"] = int(child_type.text or "")
    return out
