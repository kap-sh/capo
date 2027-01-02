"""Generated from Smithy shape ``com.amazonaws.inspector#ExclusionPreviewList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.exclusion_preview

ExclusionPreviewList: TypeAlias = list[
    "capo_inspector.types.exclusion_preview.ExclusionPreview"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExclusionPreviewList:
    import capo_inspector.types.exclusion_preview

    out: ExclusionPreviewList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.exclusion_preview._deserialize_aws_json_1_1(item)
        )
    return out
