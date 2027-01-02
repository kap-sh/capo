"""Generated from Smithy shape ``com.amazonaws.keyspaces#KeyspaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspaces.types.keyspace_summary

KeyspaceSummaryList: TypeAlias = list[
    "capo_keyspaces.types.keyspace_summary.KeyspaceSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KeyspaceSummaryList:
    import capo_keyspaces.types.keyspace_summary

    out: KeyspaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspaces.types.keyspace_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> KeyspaceSummaryList:
    import capo_keyspaces.types.keyspace_summary

    out: KeyspaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspaces.types.keyspace_summary._deserialize_cbor(item))
    return out
