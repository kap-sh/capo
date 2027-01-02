"""Generated from Smithy shape ``com.amazonaws.medicalimaging#ImageSetsMetadataSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_medical_imaging.types.image_sets_metadata_summary

ImageSetsMetadataSummaries: TypeAlias = list[
    "capo_medical_imaging.types.image_sets_metadata_summary.ImageSetsMetadataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageSetsMetadataSummaries:
    import capo_medical_imaging.types.image_sets_metadata_summary

    out: ImageSetsMetadataSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medical_imaging.types.image_sets_metadata_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ImageSetsMetadataSummaries) -> list[Any]:
    import capo_medical_imaging.types.image_sets_metadata_summary

    return [
        capo_medical_imaging.types.image_sets_metadata_summary._redact_sensitive(item)
        for item in value
    ]
