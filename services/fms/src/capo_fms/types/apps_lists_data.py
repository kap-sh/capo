"""Generated from Smithy shape ``com.amazonaws.fms#AppsListsData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.apps_list_data_summary

AppsListsData: TypeAlias = list[
    "capo_fms.types.apps_list_data_summary.AppsListDataSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppsListsData:
    import capo_fms.types.apps_list_data_summary

    out: AppsListsData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.apps_list_data_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AppsListsData:
    import capo_fms.types.apps_list_data_summary

    out: AppsListsData = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.apps_list_data_summary._deserialize_cbor(item))
    return out
