"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#ICD10CMAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.icd10_cm_attribute

ICD10CMAttributeList: TypeAlias = list[
    "capo_comprehendmedical.types.icd10_cm_attribute.ICD10CMAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ICD10CMAttributeList:
    import capo_comprehendmedical.types.icd10_cm_attribute

    out: ICD10CMAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.icd10_cm_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ICD10CMAttributeList:
    import capo_comprehendmedical.types.icd10_cm_attribute

    out: ICD10CMAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.icd10_cm_attribute._deserialize_cbor(item)
        )
    return out
