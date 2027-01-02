"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexOutputDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_media_connect_output_destination_settings


class MultiplexOutputDestination(TypedDict, closed=True):
    media_connect_settings: NotRequired[
        "capo_medialive.types.multiplex_media_connect_output_destination_settings.MultiplexMediaConnectOutputDestinationSettings"
    ]
    """Multiplex MediaConnect output destination settings."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MultiplexOutputDestination:
    out: MultiplexOutputDestination = {}  # type: ignore[typeddict-item]
    if data.get("mediaConnectSettings") is not None:
        import capo_medialive.types.multiplex_media_connect_output_destination_settings

        out["media_connect_settings"] = (
            capo_medialive.types.multiplex_media_connect_output_destination_settings._deserialize_json(
                data["mediaConnectSettings"]
            )
        )
    return out
