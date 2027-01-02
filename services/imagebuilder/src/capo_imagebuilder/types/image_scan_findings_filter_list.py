"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageScanFindingsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_scan_findings_filter

ImageScanFindingsFilterList: TypeAlias = list[
    "capo_imagebuilder.types.image_scan_findings_filter.ImageScanFindingsFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageScanFindingsFilterList) -> list:
    import capo_imagebuilder.types.image_scan_findings_filter

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.image_scan_findings_filter._serialize_json(item)
        )
    return out
