"""Generated from Smithy shape ``com.amazonaws.rekognition#EquipmentDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.covers_body_part
    import capo_rekognition.types.percent
    import capo_rekognition.types.protective_equipment_type


class EquipmentDetection(TypedDict, closed=True):
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>A bounding box surrounding the item of detected PPE.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence that Amazon Rekognition has that the bounding box (<code>BoundingBox</code>) contains an item of PPE.</p>"""
    type: NotRequired[
        "capo_rekognition.types.protective_equipment_type.ProtectiveEquipmentType"
    ]
    """<p>The type of detected PPE.</p>"""
    covers_body_part: NotRequired[
        "capo_rekognition.types.covers_body_part.CoversBodyPart"
    ]
    """<p>Information about the body part covered by the detected PPE.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EquipmentDetection:
    out: EquipmentDetection = {}  # type: ignore[typeddict-item]
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Type") is not None:
        import capo_rekognition.types.protective_equipment_type

        out["type"] = (
            capo_rekognition.types.protective_equipment_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("CoversBodyPart") is not None:
        import capo_rekognition.types.covers_body_part

        out["covers_body_part"] = (
            capo_rekognition.types.covers_body_part._deserialize_aws_json_1_1(
                data["CoversBodyPart"]
            )
        )
    return out
