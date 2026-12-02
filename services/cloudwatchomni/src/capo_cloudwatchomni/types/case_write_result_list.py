"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseWriteResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_write_result

CaseWriteResultList: TypeAlias = list[
    "capo_cloudwatchomni.types.case_write_result.CaseWriteResult"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseWriteResultList) -> list:
    import capo_cloudwatchomni.types.case_write_result

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.case_write_result.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CaseWriteResultList:
    import capo_cloudwatchomni.types.case_write_result

    out: CaseWriteResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.case_write_result.deserialize_cbor(item))
    return out
