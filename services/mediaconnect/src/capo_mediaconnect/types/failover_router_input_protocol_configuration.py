"""Generated from Smithy shape ``com.amazonaws.mediaconnect#FailoverRouterInputProtocolConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError, SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.rist_router_input_configuration
    import capo_mediaconnect.types.rtmp_push_router_input_configuration
    import capo_mediaconnect.types.rtp_router_input_configuration
    import capo_mediaconnect.types.srt_caller_router_input_configuration
    import capo_mediaconnect.types.srt_listener_router_input_configuration


class FailoverRouterInputProtocolConfigurationRistMember(TypedDict, closed=True):
    Rist: "capo_mediaconnect.types.rist_router_input_configuration.RistRouterInputConfiguration"


class FailoverRouterInputProtocolConfigurationSrtListenerMember(TypedDict, closed=True):
    SrtListener: "capo_mediaconnect.types.srt_listener_router_input_configuration.SrtListenerRouterInputConfiguration"


class FailoverRouterInputProtocolConfigurationRtmpPushMember(TypedDict, closed=True):
    RtmpPush: "capo_mediaconnect.types.rtmp_push_router_input_configuration.RtmpPushRouterInputConfiguration"


class FailoverRouterInputProtocolConfigurationSrtCallerMember(TypedDict, closed=True):
    SrtCaller: "capo_mediaconnect.types.srt_caller_router_input_configuration.SrtCallerRouterInputConfiguration"


class FailoverRouterInputProtocolConfigurationRtpMember(TypedDict, closed=True):
    Rtp: "capo_mediaconnect.types.rtp_router_input_configuration.RtpRouterInputConfiguration"


FailoverRouterInputProtocolConfiguration: TypeAlias = (
    FailoverRouterInputProtocolConfigurationRistMember
    | FailoverRouterInputProtocolConfigurationSrtListenerMember
    | FailoverRouterInputProtocolConfigurationRtmpPushMember
    | FailoverRouterInputProtocolConfigurationSrtCallerMember
    | FailoverRouterInputProtocolConfigurationRtpMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: FailoverRouterInputProtocolConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FailoverRouterInputProtocolConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Rist" in value:
        import capo_mediaconnect.types.rist_router_input_configuration

        return {
            "rist": capo_mediaconnect.types.rist_router_input_configuration._serialize_json(
                value["Rist"]
            )
        }
    elif "SrtListener" in value:
        import capo_mediaconnect.types.srt_listener_router_input_configuration

        return {
            "srtListener": capo_mediaconnect.types.srt_listener_router_input_configuration._serialize_json(
                value["SrtListener"]
            )
        }
    elif "RtmpPush" in value:
        import capo_mediaconnect.types.rtmp_push_router_input_configuration

        return {
            "rtmpPush": capo_mediaconnect.types.rtmp_push_router_input_configuration._serialize_json(
                value["RtmpPush"]
            )
        }
    elif "SrtCaller" in value:
        import capo_mediaconnect.types.srt_caller_router_input_configuration

        return {
            "srtCaller": capo_mediaconnect.types.srt_caller_router_input_configuration._serialize_json(
                value["SrtCaller"]
            )
        }
    elif "Rtp" in value:
        import capo_mediaconnect.types.rtp_router_input_configuration

        return {
            "rtp": capo_mediaconnect.types.rtp_router_input_configuration._serialize_json(
                value["Rtp"]
            )
        }
    else:
        raise SerializationError(
            "FailoverRouterInputProtocolConfiguration: no variant present"
        )


def _deserialize_json(data: dict) -> FailoverRouterInputProtocolConfiguration:
    if data.get("rist") is not None:
        import capo_mediaconnect.types.rist_router_input_configuration

        return {
            "Rist": capo_mediaconnect.types.rist_router_input_configuration._deserialize_json(
                data["rist"]
            )
        }
    elif data.get("srtListener") is not None:
        import capo_mediaconnect.types.srt_listener_router_input_configuration

        return {
            "SrtListener": capo_mediaconnect.types.srt_listener_router_input_configuration._deserialize_json(
                data["srtListener"]
            )
        }
    elif data.get("rtmpPush") is not None:
        import capo_mediaconnect.types.rtmp_push_router_input_configuration

        return {
            "RtmpPush": capo_mediaconnect.types.rtmp_push_router_input_configuration._deserialize_json(
                data["rtmpPush"]
            )
        }
    elif data.get("srtCaller") is not None:
        import capo_mediaconnect.types.srt_caller_router_input_configuration

        return {
            "SrtCaller": capo_mediaconnect.types.srt_caller_router_input_configuration._deserialize_json(
                data["srtCaller"]
            )
        }
    elif data.get("rtp") is not None:
        import capo_mediaconnect.types.rtp_router_input_configuration

        return {
            "Rtp": capo_mediaconnect.types.rtp_router_input_configuration._deserialize_json(
                data["rtp"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "FailoverRouterInputProtocolConfiguration: no recognized variant key"
        )
