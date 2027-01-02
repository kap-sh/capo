"""Generated from Smithy shape ``com.amazonaws.frauddetector#DetectorVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.detector_version_summary

DetectorVersionSummaryList: TypeAlias = list[
    "capo_frauddetector.types.detector_version_summary.DetectorVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DetectorVersionSummaryList:
    import capo_frauddetector.types.detector_version_summary

    out: DetectorVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.detector_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
