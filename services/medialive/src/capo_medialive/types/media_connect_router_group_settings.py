"""Generated from Smithy shape ``com.amazonaws.medialive#MediaConnectRouterGroupSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string


class MediaConnectRouterGroupSettings(TypedDict, closed=True):
    availability_zones: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The names of the Availability Zones in which to write output to MediaConnect Router."""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaConnectRouterGroupSettings) -> dict:
    out: dict = {}
    if "availability_zones" in value:
        import capo_medialive.types.__list_of__string

        out["availabilityZones"] = (
            capo_medialive.types.__list_of__string._serialize_json(
                value["availability_zones"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MediaConnectRouterGroupSettings:
    out: MediaConnectRouterGroupSettings = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZones") is not None:
        import capo_medialive.types.__list_of__string

        out["availability_zones"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["availabilityZones"]
            )
        )
    return out
