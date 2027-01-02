"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#SampleAesAudioSetupInformationTag``."""

from typing import Literal, TypeAlias, cast

SampleAesAudioSetupInformationTag: TypeAlias = Literal[
    "SEPARATE",
    "COMBINED_WITH_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SampleAesAudioSetupInformationTag) -> str:
    return value


def _deserialize_json(data: str) -> SampleAesAudioSetupInformationTag:
    return cast(SampleAesAudioSetupInformationTag, data)
