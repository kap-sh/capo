"""Generated from Smithy shape ``com.amazonaws.directconnect#Locations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.location_list


class Locations(TypedDict, closed=True):
    locations: NotRequired["capo_direct_connect.types.location_list.LocationList"]
    """<p>The locations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Locations:
    out: Locations = {}  # type: ignore[typeddict-item]
    if data.get("locations") is not None:
        import capo_direct_connect.types.location_list

        out["locations"] = (
            capo_direct_connect.types.location_list._deserialize_aws_json_1_1(
                data["locations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Locations:
    out: Locations = {}  # type: ignore[typeddict-item]
    if data.get("locations") is not None:
        import capo_direct_connect.types.location_list

        out["locations"] = capo_direct_connect.types.location_list._deserialize_cbor(
            data["locations"]
        )
    return out
