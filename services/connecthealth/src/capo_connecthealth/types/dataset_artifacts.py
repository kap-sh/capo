"""Generated from Smithy shape ``com.amazonaws.connecthealth#DatasetArtifacts``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connecthealth.errors import DeserializationError
from capo_connecthealth.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connecthealth.types.medical_coding_dataset_artifacts


class DatasetArtifactsMedicalCodingMember(TypedDict, closed=True):
    medicalCoding: "capo_connecthealth.types.medical_coding_dataset_artifacts.MedicalCodingDatasetArtifacts"


DatasetArtifacts: TypeAlias = DatasetArtifactsMedicalCodingMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatasetArtifacts:
    if data.get("medicalCoding") is not None:
        import capo_connecthealth.types.medical_coding_dataset_artifacts

        return {
            "medicalCoding": capo_connecthealth.types.medical_coding_dataset_artifacts._deserialize_json(
                data["medicalCoding"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DatasetArtifacts: no recognized variant key")
