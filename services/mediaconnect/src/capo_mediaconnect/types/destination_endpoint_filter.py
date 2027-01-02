"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DestinationEndpointFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_endpoint_type_list
    import capo_mediaconnect.types.string_list


class DestinationEndpointFilterRegionNamesMember(TypedDict, closed=True):
    RegionNames: "capo_mediaconnect.types.string_list.StringList"


class DestinationEndpointFilterDestinationTypesMember(TypedDict, closed=True):
    DestinationTypes: "capo_mediaconnect.types.destination_endpoint_type_list.DestinationEndpointTypeList"


class DestinationEndpointFilterNameContainsMember(TypedDict, closed=True):
    NameContains: "capo_mediaconnect.types.string_list.StringList"


DestinationEndpointFilter: TypeAlias = (
    DestinationEndpointFilterRegionNamesMember
    | DestinationEndpointFilterDestinationTypesMember
    | DestinationEndpointFilterNameContainsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationEndpointFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DestinationEndpointFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RegionNames" in value:
        import capo_mediaconnect.types.string_list

        return {
            "regionNames": capo_mediaconnect.types.string_list._serialize_json(
                value["RegionNames"]
            )
        }
    elif "DestinationTypes" in value:
        import capo_mediaconnect.types.destination_endpoint_type_list

        return {
            "destinationTypes": capo_mediaconnect.types.destination_endpoint_type_list._serialize_json(
                value["DestinationTypes"]
            )
        }
    elif "NameContains" in value:
        import capo_mediaconnect.types.string_list

        return {
            "nameContains": capo_mediaconnect.types.string_list._serialize_json(
                value["NameContains"]
            )
        }
    else:
        raise SerializationError("DestinationEndpointFilter: no variant present")
