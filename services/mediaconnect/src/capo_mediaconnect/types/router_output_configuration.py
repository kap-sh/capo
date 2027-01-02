"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError, SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_connect_flow_router_output_configuration
    import capo_mediaconnect.types.media_live_input_router_output_configuration
    import capo_mediaconnect.types.source_endpoint_router_output_configuration
    import capo_mediaconnect.types.standard_router_output_configuration


class RouterOutputConfigurationStandardMember(TypedDict, closed=True):
    Standard: "capo_mediaconnect.types.standard_router_output_configuration.StandardRouterOutputConfiguration"


class RouterOutputConfigurationMediaConnectFlowMember(TypedDict, closed=True):
    MediaConnectFlow: "capo_mediaconnect.types.media_connect_flow_router_output_configuration.MediaConnectFlowRouterOutputConfiguration"


class RouterOutputConfigurationMediaLiveInputMember(TypedDict, closed=True):
    MediaLiveInput: "capo_mediaconnect.types.media_live_input_router_output_configuration.MediaLiveInputRouterOutputConfiguration"


class RouterOutputConfigurationSourceEndpointMember(TypedDict, closed=True):
    SourceEndpoint: "capo_mediaconnect.types.source_endpoint_router_output_configuration.SourceEndpointRouterOutputConfiguration"


RouterOutputConfiguration: TypeAlias = (
    RouterOutputConfigurationStandardMember
    | RouterOutputConfigurationMediaConnectFlowMember
    | RouterOutputConfigurationMediaLiveInputMember
    | RouterOutputConfigurationSourceEndpointMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RouterOutputConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RouterOutputConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Standard" in value:
        import capo_mediaconnect.types.standard_router_output_configuration

        return {
            "standard": capo_mediaconnect.types.standard_router_output_configuration._serialize_json(
                value["Standard"]
            )
        }
    elif "MediaConnectFlow" in value:
        import capo_mediaconnect.types.media_connect_flow_router_output_configuration

        return {
            "mediaConnectFlow": capo_mediaconnect.types.media_connect_flow_router_output_configuration._serialize_json(
                value["MediaConnectFlow"]
            )
        }
    elif "MediaLiveInput" in value:
        import capo_mediaconnect.types.media_live_input_router_output_configuration

        return {
            "mediaLiveInput": capo_mediaconnect.types.media_live_input_router_output_configuration._serialize_json(
                value["MediaLiveInput"]
            )
        }
    elif "SourceEndpoint" in value:
        import capo_mediaconnect.types.source_endpoint_router_output_configuration

        return {
            "sourceEndpoint": capo_mediaconnect.types.source_endpoint_router_output_configuration._serialize_json(
                value["SourceEndpoint"]
            )
        }
    else:
        raise SerializationError("RouterOutputConfiguration: no variant present")


def _deserialize_json(data: dict) -> RouterOutputConfiguration:
    if data.get("standard") is not None:
        import capo_mediaconnect.types.standard_router_output_configuration

        return {
            "Standard": capo_mediaconnect.types.standard_router_output_configuration._deserialize_json(
                data["standard"]
            )
        }
    elif data.get("mediaConnectFlow") is not None:
        import capo_mediaconnect.types.media_connect_flow_router_output_configuration

        return {
            "MediaConnectFlow": capo_mediaconnect.types.media_connect_flow_router_output_configuration._deserialize_json(
                data["mediaConnectFlow"]
            )
        }
    elif data.get("mediaLiveInput") is not None:
        import capo_mediaconnect.types.media_live_input_router_output_configuration

        return {
            "MediaLiveInput": capo_mediaconnect.types.media_live_input_router_output_configuration._deserialize_json(
                data["mediaLiveInput"]
            )
        }
    elif data.get("sourceEndpoint") is not None:
        import capo_mediaconnect.types.source_endpoint_router_output_configuration

        return {
            "SourceEndpoint": capo_mediaconnect.types.source_endpoint_router_output_configuration._deserialize_json(
                data["sourceEndpoint"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RouterOutputConfiguration: no recognized variant key"
        )
