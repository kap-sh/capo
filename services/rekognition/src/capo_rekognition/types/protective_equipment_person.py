"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentPerson``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.body_parts
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.percent
    import capo_rekognition.types.u_integer


class ProtectiveEquipmentPerson(TypedDict, closed=True):
    body_parts: NotRequired["capo_rekognition.types.body_parts.BodyParts"]
    """<p>An array of body parts detected on a person's body (including body parts without PPE). </p>"""
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>A bounding box around the detected person.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence that Amazon Rekognition has that the bounding box contains a person.</p>"""
    id: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The identifier for the detected person. The identifier is only unique for a single call to <code>DetectProtectiveEquipment</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProtectiveEquipmentPerson:
    out: ProtectiveEquipmentPerson = {}  # type: ignore[typeddict-item]
    if data.get("BodyParts") is not None:
        import capo_rekognition.types.body_parts

        out["body_parts"] = capo_rekognition.types.body_parts._deserialize_aws_json_1_1(
            data["BodyParts"]
        )
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
