"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentBodyPart``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.body_part
    import capo_rekognition.types.equipment_detections
    import capo_rekognition.types.percent


class ProtectiveEquipmentBodyPart(TypedDict, closed=True):
    name: NotRequired["capo_rekognition.types.body_part.BodyPart"]
    """<p>The detected body part.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence that Amazon Rekognition has in the detection accuracy of the detected body part. </p>"""
    equipment_detections: NotRequired[
        "capo_rekognition.types.equipment_detections.EquipmentDetections"
    ]
    """<p>An array of Personal Protective Equipment items detected around a body part.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProtectiveEquipmentBodyPart:
    out: ProtectiveEquipmentBodyPart = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_rekognition.types.body_part

        out["name"] = capo_rekognition.types.body_part._deserialize_aws_json_1_1(
            data["Name"]
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("EquipmentDetections") is not None:
        import capo_rekognition.types.equipment_detections

        out["equipment_detections"] = (
            capo_rekognition.types.equipment_detections._deserialize_aws_json_1_1(
                data["EquipmentDetections"]
            )
        )
    return out
