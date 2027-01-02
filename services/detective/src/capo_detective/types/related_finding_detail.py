"""Generated from Smithy shape ``com.amazonaws.detective#RelatedFindingDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.entity_arn
    import capo_detective.types.ip_address
    import capo_detective.types.type


class RelatedFindingDetail(TypedDict, closed=True):
    arn: NotRequired["capo_detective.types.entity_arn.EntityArn"]
    """<p>The Amazon Resource Name (ARN) of the related finding.</p>"""
    type: NotRequired["capo_detective.types.type.Type"]
    """<p>The type of finding.</p>"""
    ip_address: NotRequired["capo_detective.types.ip_address.IpAddress"]
    """<p>The IP address of the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RelatedFindingDetail:
    out: RelatedFindingDetail = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    return out
