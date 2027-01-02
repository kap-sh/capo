"""Generated from Smithy shape ``com.amazonaws.mediaconnect#FailoverRouterInputProtocolConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.failover_router_input_protocol_configuration

FailoverRouterInputProtocolConfigurationList: TypeAlias = list[
    "capo_mediaconnect.types.failover_router_input_protocol_configuration.FailoverRouterInputProtocolConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FailoverRouterInputProtocolConfigurationList) -> list:
    import capo_mediaconnect.types.failover_router_input_protocol_configuration

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.failover_router_input_protocol_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> FailoverRouterInputProtocolConfigurationList:
    import capo_mediaconnect.types.failover_router_input_protocol_configuration

    out: FailoverRouterInputProtocolConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.failover_router_input_protocol_configuration._deserialize_json(
                item
            )
        )
    return out
