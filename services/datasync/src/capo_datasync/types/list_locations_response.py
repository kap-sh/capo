"""Generated from Smithy shape ``com.amazonaws.datasync#ListLocationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.location_list
    import capo_datasync.types.next_token


class ListLocationsResponse(TypedDict, closed=True):
    locations: NotRequired["capo_datasync.types.location_list.LocationList"]
    """<p>An array that contains a list of locations.</p>"""
    next_token: NotRequired["capo_datasync.types.next_token.NextToken"]
    """<p>An opaque string that indicates the position at which to begin returning the next list of locations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLocationsResponse:
    out: ListLocationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Locations") is not None:
        import capo_datasync.types.location_list

        out["locations"] = capo_datasync.types.location_list._deserialize_aws_json_1_1(
            data["Locations"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListLocationsResponse:
    out: ListLocationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Locations") is not None:
        import capo_datasync.types.location_list

        out["locations"] = capo_datasync.types.location_list._deserialize_cbor(
            data["Locations"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
