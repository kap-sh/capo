"""Generated from Smithy shape ``com.amazonaws.connect#PotentialAudioQualityIssues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.potential_audio_quality_issue

PotentialAudioQualityIssues: TypeAlias = list[
    "capo_connect.types.potential_audio_quality_issue.PotentialAudioQualityIssue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PotentialAudioQualityIssues:
    return [item for item in data if item is not None]
