"""Generated from Smithy shape ``com.amazonaws.assurance#ChatSessionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.chat_session_summary

ChatSessionSummaryList: TypeAlias = list[
    "capo_assurance.types.chat_session_summary.ChatSessionSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatSessionSummaryList) -> list:
    import capo_assurance.types.chat_session_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.chat_session_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ChatSessionSummaryList:
    import capo_assurance.types.chat_session_summary

    out: ChatSessionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.chat_session_summary.deserialize_cbor(item))
    return out
