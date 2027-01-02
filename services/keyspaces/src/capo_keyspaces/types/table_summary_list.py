"""Generated from Smithy shape ``com.amazonaws.keyspaces#TableSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspaces.types.table_summary

TableSummaryList: TypeAlias = list["capo_keyspaces.types.table_summary.TableSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TableSummaryList:
    import capo_keyspaces.types.table_summary

    out: TableSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspaces.types.table_summary._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TableSummaryList:
    import capo_keyspaces.types.table_summary

    out: TableSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspaces.types.table_summary._deserialize_cbor(item))
    return out
