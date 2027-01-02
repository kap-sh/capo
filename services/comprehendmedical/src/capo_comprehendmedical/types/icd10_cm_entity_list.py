"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#ICD10CMEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.icd10_cm_entity

ICD10CMEntityList: TypeAlias = list[
    "capo_comprehendmedical.types.icd10_cm_entity.ICD10CMEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ICD10CMEntityList:
    import capo_comprehendmedical.types.icd10_cm_entity

    out: ICD10CMEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.icd10_cm_entity._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ICD10CMEntityList:
    import capo_comprehendmedical.types.icd10_cm_entity

    out: ICD10CMEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.icd10_cm_entity._deserialize_cbor(item))
    return out
