"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseTurnList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_turn

CaseTurnList: TypeAlias = list["capo_cloudwatchomni.types.case_turn.CaseTurn"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CaseTurnList) -> list:
    import capo_cloudwatchomni.types.case_turn

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.case_turn._serialize_cbor(item))
    return out


def _redact_sensitive(value: CaseTurnList) -> list[Any]:
    import capo_cloudwatchomni.types.case_turn

    return [
        capo_cloudwatchomni.types.case_turn._redact_sensitive(item) for item in value
    ]
