"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectProtectiveEquipmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.protective_equipment_persons
    import capo_rekognition.types.protective_equipment_summary
    import capo_rekognition.types.string


class DetectProtectiveEquipmentResponse(TypedDict, closed=True):
    protective_equipment_model_version: NotRequired[
        "capo_rekognition.types.string.String"
    ]
    """<p>The version number of the PPE detection model used to detect PPE in the image.</p>"""
    persons: NotRequired[
        "capo_rekognition.types.protective_equipment_persons.ProtectiveEquipmentPersons"
    ]
    """<p>An array of persons detected in the image (including persons not wearing PPE).</p>"""
    summary: NotRequired[
        "capo_rekognition.types.protective_equipment_summary.ProtectiveEquipmentSummary"
    ]
    """<p>Summary information for the types of PPE specified in the <code>SummarizationAttributes</code> input parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectProtectiveEquipmentResponse:
    out: DetectProtectiveEquipmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProtectiveEquipmentModelVersion") is not None:
        out["protective_equipment_model_version"] = data[
            "ProtectiveEquipmentModelVersion"
        ]
    if data.get("Persons") is not None:
        import capo_rekognition.types.protective_equipment_persons

        out["persons"] = (
            capo_rekognition.types.protective_equipment_persons._deserialize_aws_json_1_1(
                data["Persons"]
            )
        )
    if data.get("Summary") is not None:
        import capo_rekognition.types.protective_equipment_summary

        out["summary"] = (
            capo_rekognition.types.protective_equipment_summary._deserialize_aws_json_1_1(
                data["Summary"]
            )
        )
    return out
