"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageScanFindingAggregationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_scan_finding_aggregation

ImageScanFindingAggregationsList: TypeAlias = list[
    "capo_imagebuilder.types.image_scan_finding_aggregation.ImageScanFindingAggregation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageScanFindingAggregationsList:
    import capo_imagebuilder.types.image_scan_finding_aggregation

    out: ImageScanFindingAggregationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.image_scan_finding_aggregation._deserialize_json(
                item
            )
        )
    return out
