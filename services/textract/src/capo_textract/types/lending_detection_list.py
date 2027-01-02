"""Generated from Smithy shape ``com.amazonaws.textract#LendingDetectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.lending_detection

LendingDetectionList: TypeAlias = list[
    "capo_textract.types.lending_detection.LendingDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LendingDetectionList:
    import capo_textract.types.lending_detection

    out: LendingDetectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.lending_detection._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LendingDetectionList:
    import capo_textract.types.lending_detection

    out: LendingDetectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.lending_detection._deserialize_cbor(item))
    return out
