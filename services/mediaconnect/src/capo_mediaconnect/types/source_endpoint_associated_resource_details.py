"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointAssociatedResourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_source_endpoint_associated_resource_details
    import capo_mediaconnect.types.standard_source_endpoint_associated_resource_details


class SourceEndpointAssociatedResourceDetailsStandardMember(TypedDict, closed=True):
    Standard: "capo_mediaconnect.types.standard_source_endpoint_associated_resource_details.StandardSourceEndpointAssociatedResourceDetails"


class SourceEndpointAssociatedResourceDetailsRouterOutputMember(TypedDict, closed=True):
    RouterOutput: "capo_mediaconnect.types.router_output_source_endpoint_associated_resource_details.RouterOutputSourceEndpointAssociatedResourceDetails"


SourceEndpointAssociatedResourceDetails: TypeAlias = (
    SourceEndpointAssociatedResourceDetailsStandardMember
    | SourceEndpointAssociatedResourceDetailsRouterOutputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceEndpointAssociatedResourceDetails:
    if data.get("standard") is not None:
        import capo_mediaconnect.types.standard_source_endpoint_associated_resource_details

        return {
            "Standard": capo_mediaconnect.types.standard_source_endpoint_associated_resource_details._deserialize_json(
                data["standard"]
            )
        }
    elif data.get("routerOutput") is not None:
        import capo_mediaconnect.types.router_output_source_endpoint_associated_resource_details

        return {
            "RouterOutput": capo_mediaconnect.types.router_output_source_endpoint_associated_resource_details._deserialize_json(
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
            "SourceEndpointAssociatedResourceDetails: no recognized variant key"
        )
