"""Generated from Smithy shape ``com.amazonaws.frauddetector#DetectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.detector

DetectorList: TypeAlias = list["capo_frauddetector.types.detector.Detector"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DetectorList:
    import capo_frauddetector.types.detector

    out: DetectorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.detector._deserialize_aws_json_1_1(item))
    return out
