"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CompositionThumbnailConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.composition_thumbnail_configuration

CompositionThumbnailConfigurationList: TypeAlias = list[
    "capo_ivs_realtime.types.composition_thumbnail_configuration.CompositionThumbnailConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CompositionThumbnailConfigurationList) -> list:
    import capo_ivs_realtime.types.composition_thumbnail_configuration

    out: list = []
    for item in value:
        out.append(
            capo_ivs_realtime.types.composition_thumbnail_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> CompositionThumbnailConfigurationList:
    import capo_ivs_realtime.types.composition_thumbnail_configuration

    out: CompositionThumbnailConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs_realtime.types.composition_thumbnail_configuration._deserialize_json(
                item
            )
        )
    return out
