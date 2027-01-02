"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.source_endpoint_type_list
    import capo_mediaconnect.types.string_list


class SourceEndpointFilterRegionNamesMember(TypedDict, closed=True):
    RegionNames: "capo_mediaconnect.types.string_list.StringList"


class SourceEndpointFilterSourceTypesMember(TypedDict, closed=True):
    SourceTypes: (
        "capo_mediaconnect.types.source_endpoint_type_list.SourceEndpointTypeList"
    )


class SourceEndpointFilterNameContainsMember(TypedDict, closed=True):
    NameContains: "capo_mediaconnect.types.string_list.StringList"


SourceEndpointFilter: TypeAlias = (
    SourceEndpointFilterRegionNamesMember
    | SourceEndpointFilterSourceTypesMember
    | SourceEndpointFilterNameContainsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SourceEndpointFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SourceEndpointFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RegionNames" in value:
        import capo_mediaconnect.types.string_list

        return {
            "regionNames": capo_mediaconnect.types.string_list._serialize_json(
                value["RegionNames"]
            )
        }
    elif "SourceTypes" in value:
        import capo_mediaconnect.types.source_endpoint_type_list

        return {
            "sourceTypes": capo_mediaconnect.types.source_endpoint_type_list._serialize_json(
                value["SourceTypes"]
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
        raise SerializationError("SourceEndpointFilter: no variant present")
