"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseTurnList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_turn

CaseTurnList: TypeAlias = list["capo_cloudwatchomni.types.case_turn.CaseTurn"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseTurnList) -> list:
    import capo_cloudwatchomni.types.case_turn

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.case_turn.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CaseTurnList:
    import capo_cloudwatchomni.types.case_turn

    out: CaseTurnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.case_turn.deserialize_cbor(item))
    return out


def redact_sensitive(value: CaseTurnList) -> list[Any]:
    import capo_cloudwatchomni.types.case_turn

    return [
        capo_cloudwatchomni.types.case_turn.redact_sensitive(item) for item in value
    ]
