"""Generated from Smithy shape ``com.amazonaws.ecr#EnhancedImageScanFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.enhanced_image_scan_finding

EnhancedImageScanFindingList: TypeAlias = list[
    "capo_ecr.types.enhanced_image_scan_finding.EnhancedImageScanFinding"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EnhancedImageScanFindingList:
    import capo_ecr.types.enhanced_image_scan_finding

    out: EnhancedImageScanFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.enhanced_image_scan_finding._deserialize_aws_json_1_1(item)
        )
    return out
