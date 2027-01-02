"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AutoInvestigationEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.auto_investigation_entry

AutoInvestigationEntryList: TypeAlias = list[
    "capo_cloudwatchomni.types.auto_investigation_entry.AutoInvestigationEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoInvestigationEntryList) -> list:
    import capo_cloudwatchomni.types.auto_investigation_entry

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.auto_investigation_entry._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> AutoInvestigationEntryList:
    import capo_cloudwatchomni.types.auto_investigation_entry

    out: AutoInvestigationEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.auto_investigation_entry._deserialize_cbor(item)
        )
    return out
