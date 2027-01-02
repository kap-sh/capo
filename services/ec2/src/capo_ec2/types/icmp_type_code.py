"""Generated from Smithy shape ``com.amazonaws.ec2#IcmpTypeCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer


class IcmpTypeCode(TypedDict, closed=True):
    code: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The ICMP code. A value of -1 means all codes for the specified ICMP type.</p>"""
    type: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The ICMP type. A value of -1 means all types.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: IcmpTypeCode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "code" in value:
        pairs.append((f"{key_prefix}Code", str(value["code"])))
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))


def _deserialize_ec2_query(el: Element) -> IcmpTypeCode:
    out: IcmpTypeCode = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        out["code"] = int(child_code.text or "")
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = int(child_type.text or "")
    return out
