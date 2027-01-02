"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DvbNitSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min0_max65535
    import capo_mediaconvert.types.__integer_min25_max10000
    import capo_mediaconvert.types.__string_min1_max256


class DvbNitSettings(TypedDict, closed=True):
    network_id: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max65535.__integerMin0Max65535"
    ]
    """The numeric value placed in the Network Information Table (NIT)."""
    network_name: NotRequired[
        "capo_mediaconvert.types.__string_min1_max256.__stringMin1Max256"
    ]
    """The network name text placed in the network_name_descriptor inside the Network Information Table. Maximum length is 256 characters."""
    nit_interval: NotRequired[
        "capo_mediaconvert.types.__integer_min25_max10000.__integerMin25Max10000"
    ]
    """The number of milliseconds between instances of this table in the output transport stream."""


# --- restJson1 ser/de ---
def _serialize_json(value: DvbNitSettings) -> dict:
    out: dict = {}
    if "network_id" in value:
        out["networkId"] = value["network_id"]
    if "network_name" in value:
        out["networkName"] = value["network_name"]
    if "nit_interval" in value:
        out["nitInterval"] = value["nit_interval"]
    return out


def _deserialize_json(data: dict) -> DvbNitSettings:
    out: DvbNitSettings = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    if data.get("networkName") is not None:
        out["network_name"] = data["networkName"]
    if data.get("nitInterval") is not None:
        out["nit_interval"] = data["nitInterval"]
    return out
