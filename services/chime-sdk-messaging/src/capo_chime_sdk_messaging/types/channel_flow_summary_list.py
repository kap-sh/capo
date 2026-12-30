"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelFlowSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_flow_summary

ChannelFlowSummaryList: TypeAlias = list[
    "capo_chime_sdk_messaging.types.channel_flow_summary.ChannelFlowSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ChannelFlowSummaryList:
    import capo_chime_sdk_messaging.types.channel_flow_summary

    out: ChannelFlowSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_messaging.types.channel_flow_summary.deserialize_json(item)
        )
    return out


def redact_sensitive(value: ChannelFlowSummaryList) -> list[Any]:
    import capo_chime_sdk_messaging.types.channel_flow_summary

    return [
        capo_chime_sdk_messaging.types.channel_flow_summary.redact_sensitive(item)
        for item in value
    ]
