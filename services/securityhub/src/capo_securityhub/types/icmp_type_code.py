"""Generated from Smithy shape ``com.amazonaws.securityhub#IcmpTypeCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class IcmpTypeCode(TypedDict, closed=True):
    code: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The ICMP code for which to deny or allow access. To deny or allow all codes, use the value <code>-1</code>.</p>"""
    type: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The ICMP type for which to deny or allow access. To deny or allow all types, use the value <code>-1</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IcmpTypeCode) -> dict:
    out: dict = {}
    if "code" in value:
        out["Code"] = value["code"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> IcmpTypeCode:
    out: IcmpTypeCode = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
