"""Generated from Smithy shape ``com.amazonaws.panorama#ProvisionDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.description
    import capo_panorama.types.device_name
    import capo_panorama.types.network_payload
    import capo_panorama.types.tag_map


class ProvisionDeviceRequest(TypedDict, closed=True):
    name: "capo_panorama.types.device_name.DeviceName"
    """<p>A name for the device.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>A description for the device.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>Tags for the device.</p>"""
    networking_configuration: NotRequired[
        "capo_panorama.types.network_payload.NetworkPayload"
    ]
    """<p>A networking configuration for the device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProvisionDeviceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_panorama.types.tag_map

        out["Tags"] = capo_panorama.types.tag_map._serialize_json(value["tags"])
    if "networking_configuration" in value:
        import capo_panorama.types.network_payload

        out["NetworkingConfiguration"] = (
            capo_panorama.types.network_payload._serialize_json(
                value["networking_configuration"]
            )
        )
    return out
