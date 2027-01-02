"""Generated from Smithy shape ``com.amazonaws.fms#ProtocolsListsData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.protocols_list_data_summary

ProtocolsListsData: TypeAlias = list[
    "capo_fms.types.protocols_list_data_summary.ProtocolsListDataSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProtocolsListsData:
    import capo_fms.types.protocols_list_data_summary

    out: ProtocolsListsData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.protocols_list_data_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProtocolsListsData:
    import capo_fms.types.protocols_list_data_summary

    out: ProtocolsListsData = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.protocols_list_data_summary._deserialize_cbor(item))
    return out
