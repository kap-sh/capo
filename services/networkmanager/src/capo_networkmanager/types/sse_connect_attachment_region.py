"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectAttachmentRegion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code


class SseConnectAttachmentRegion(TypedDict, closed=True):
    region_name: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The name of the Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectAttachmentRegion) -> dict:
    out: dict = {}
    if "region_name" in value:
        out["RegionName"] = value["region_name"]
    return out


def deserialize_json(data: dict) -> SseConnectAttachmentRegion:
    out: SseConnectAttachmentRegion = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    return out
