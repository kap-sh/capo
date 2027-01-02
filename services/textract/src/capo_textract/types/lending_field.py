"""Generated from Smithy shape ``com.amazonaws.textract#LendingField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.lending_detection
    import capo_textract.types.lending_detection_list
    import capo_textract.types.string


class LendingField(TypedDict, closed=True):
    type: NotRequired["capo_textract.types.string.String"]
    """<p>The type of the lending document.</p>"""
    key_detection: NotRequired["capo_textract.types.lending_detection.LendingDetection"]
    value_detections: NotRequired[
        "capo_textract.types.lending_detection_list.LendingDetectionList"
    ]
    """<p>An array of LendingDetection objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LendingField:
    out: LendingField = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("KeyDetection") is not None:
        import capo_textract.types.lending_detection

        out["key_detection"] = (
            capo_textract.types.lending_detection._deserialize_aws_json_1_1(
                data["KeyDetection"]
            )
        )
    if data.get("ValueDetections") is not None:
        import capo_textract.types.lending_detection_list

        out["value_detections"] = (
            capo_textract.types.lending_detection_list._deserialize_aws_json_1_1(
                data["ValueDetections"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LendingField:
    out: LendingField = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("KeyDetection") is not None:
        import capo_textract.types.lending_detection

        out["key_detection"] = capo_textract.types.lending_detection._deserialize_cbor(
            data["KeyDetection"]
        )
    if data.get("ValueDetections") is not None:
        import capo_textract.types.lending_detection_list

        out["value_detections"] = (
            capo_textract.types.lending_detection_list._deserialize_cbor(
                data["ValueDetections"]
            )
        )
    return out
