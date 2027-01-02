"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#SNOMEDCTEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.snomedct_entity

SNOMEDCTEntityList: TypeAlias = list[
    "capo_comprehendmedical.types.snomedct_entity.SNOMEDCTEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SNOMEDCTEntityList:
    import capo_comprehendmedical.types.snomedct_entity

    out: SNOMEDCTEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.snomedct_entity._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SNOMEDCTEntityList:
    import capo_comprehendmedical.types.snomedct_entity

    out: SNOMEDCTEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.snomedct_entity._deserialize_cbor(item))
    return out
