"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointConnectionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_source_endpoint_connection_details
    import capo_mediaconnect.types.standard_source_endpoint_connection_details


class SourceEndpointConnectionDetailsStandardMember(TypedDict, closed=True):
    Standard: "capo_mediaconnect.types.standard_source_endpoint_connection_details.StandardSourceEndpointConnectionDetails"


class SourceEndpointConnectionDetailsRouterOutputMember(TypedDict, closed=True):
    RouterOutput: "capo_mediaconnect.types.router_output_source_endpoint_connection_details.RouterOutputSourceEndpointConnectionDetails"


SourceEndpointConnectionDetails: TypeAlias = (
    SourceEndpointConnectionDetailsStandardMember
    | SourceEndpointConnectionDetailsRouterOutputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceEndpointConnectionDetails:
    if data.get("standard") is not None:
        import capo_mediaconnect.types.standard_source_endpoint_connection_details

        return {
            "Standard": capo_mediaconnect.types.standard_source_endpoint_connection_details._deserialize_json(
                data["standard"]
            )
        }
    elif data.get("routerOutput") is not None:
        import capo_mediaconnect.types.router_output_source_endpoint_connection_details

        return {
            "RouterOutput": capo_mediaconnect.types.router_output_source_endpoint_connection_details._deserialize_json(
                data["routerOutput"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "SourceEndpointConnectionDetails: no recognized variant key"
        )
