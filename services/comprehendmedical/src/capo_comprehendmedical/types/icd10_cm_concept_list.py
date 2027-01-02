"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#ICD10CMConceptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.icd10_cm_concept

ICD10CMConceptList: TypeAlias = list[
    "capo_comprehendmedical.types.icd10_cm_concept.ICD10CMConcept"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ICD10CMConceptList:
    import capo_comprehendmedical.types.icd10_cm_concept

    out: ICD10CMConceptList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.icd10_cm_concept._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ICD10CMConceptList:
    import capo_comprehendmedical.types.icd10_cm_concept

    out: ICD10CMConceptList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.icd10_cm_concept._deserialize_cbor(item)
        )
    return out
