"""Generated from Smithy shape ``com.amazonaws.context#ConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.connection_summary

ConnectionSummaryList: TypeAlias = list[
    "capo_context.types.connection_summary.ConnectionSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionSummaryList) -> list:
    import capo_context.types.connection_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.connection_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ConnectionSummaryList:
    import capo_context.types.connection_summary

    out: ConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.connection_summary.deserialize_cbor(item))
    return out
