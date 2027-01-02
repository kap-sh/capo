"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageScanFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.image_scan_finding

ImageScanFindingList: TypeAlias = list[
    "capo_ecr_public.types.image_scan_finding.ImageScanFinding"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageScanFindingList:
    import capo_ecr_public.types.image_scan_finding

    out: ImageScanFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.image_scan_finding._deserialize_aws_json_1_1(item)
        )
    return out
