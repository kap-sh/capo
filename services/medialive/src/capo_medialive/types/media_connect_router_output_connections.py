"""Generated from Smithy shape ``com.amazonaws.medialive#MediaConnectRouterOutputConnections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.media_connect_router_output_connection

MediaConnectRouterOutputConnections: TypeAlias = dict[
    "capo_medialive.types.__string.__string",
    "capo_medialive.types.media_connect_router_output_connection.MediaConnectRouterOutputConnection",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MediaConnectRouterOutputConnections:
    out: MediaConnectRouterOutputConnections = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_medialive.types.media_connect_router_output_connection

        out[key] = (
            capo_medialive.types.media_connect_router_output_connection._deserialize_json(
                value
            )
        )
    return out
