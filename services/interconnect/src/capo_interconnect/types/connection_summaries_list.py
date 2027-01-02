"""Generated from Smithy shape ``com.amazonaws.interconnect#ConnectionSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.connection_summary

ConnectionSummariesList: TypeAlias = list[
    "capo_interconnect.types.connection_summary.ConnectionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectionSummariesList:
    import capo_interconnect.types.connection_summary

    out: ConnectionSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.connection_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConnectionSummariesList:
    import capo_interconnect.types.connection_summary

    out: ConnectionSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_interconnect.types.connection_summary._deserialize_cbor(item))
    return out
