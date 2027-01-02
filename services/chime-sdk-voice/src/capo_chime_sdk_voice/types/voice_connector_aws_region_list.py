"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#VoiceConnectorAwsRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_aws_region

VoiceConnectorAwsRegionList: TypeAlias = list[
    "capo_chime_sdk_voice.types.voice_connector_aws_region.VoiceConnectorAwsRegion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VoiceConnectorAwsRegionList:
    import capo_chime_sdk_voice.types.voice_connector_aws_region

    out: VoiceConnectorAwsRegionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.voice_connector_aws_region._deserialize_json(
                item
            )
        )
    return out
