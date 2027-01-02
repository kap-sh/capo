"""Generated from Smithy shape ``com.amazonaws.textract#PredictionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.prediction

PredictionList: TypeAlias = list["capo_textract.types.prediction.Prediction"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictionList:
    import capo_textract.types.prediction

    out: PredictionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.prediction._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PredictionList:
    import capo_textract.types.prediction

    out: PredictionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.prediction._deserialize_cbor(item))
    return out
