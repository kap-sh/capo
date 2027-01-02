"""Generated from Smithy shape ``com.amazonaws.rekognition#ProtectiveEquipmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.protective_equipment_person_ids


class ProtectiveEquipmentSummary(TypedDict, closed=True):
    persons_with_required_equipment: NotRequired[
        "capo_rekognition.types.protective_equipment_person_ids.ProtectiveEquipmentPersonIds"
    ]
    """<p>An array of IDs for persons who are wearing detected personal protective equipment. </p>"""
    persons_without_required_equipment: NotRequired[
        "capo_rekognition.types.protective_equipment_person_ids.ProtectiveEquipmentPersonIds"
    ]
    """<p>An array of IDs for persons who are not wearing all of the types of PPE specified in the <code>RequiredEquipmentTypes</code> field of the detected personal protective equipment. </p>"""
    persons_indeterminate: NotRequired[
        "capo_rekognition.types.protective_equipment_person_ids.ProtectiveEquipmentPersonIds"
    ]
    """<p>An array of IDs for persons where it was not possible to determine if they are wearing personal protective equipment. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProtectiveEquipmentSummary:
    out: ProtectiveEquipmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("PersonsWithRequiredEquipment") is not None:
        import capo_rekognition.types.protective_equipment_person_ids

        out["persons_with_required_equipment"] = (
            capo_rekognition.types.protective_equipment_person_ids._deserialize_aws_json_1_1(
                data["PersonsWithRequiredEquipment"]
            )
        )
    if data.get("PersonsWithoutRequiredEquipment") is not None:
        import capo_rekognition.types.protective_equipment_person_ids

        out["persons_without_required_equipment"] = (
            capo_rekognition.types.protective_equipment_person_ids._deserialize_aws_json_1_1(
                data["PersonsWithoutRequiredEquipment"]
            )
        )
    if data.get("PersonsIndeterminate") is not None:
        import capo_rekognition.types.protective_equipment_person_ids

        out["persons_indeterminate"] = (
            capo_rekognition.types.protective_equipment_person_ids._deserialize_aws_json_1_1(
                data["PersonsIndeterminate"]
            )
        )
    return out
