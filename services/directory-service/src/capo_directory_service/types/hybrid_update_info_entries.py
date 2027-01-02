"""Generated from Smithy shape ``com.amazonaws.directoryservice#HybridUpdateInfoEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.hybrid_update_info_entry

HybridUpdateInfoEntries: TypeAlias = list[
    "capo_directory_service.types.hybrid_update_info_entry.HybridUpdateInfoEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HybridUpdateInfoEntries:
    import capo_directory_service.types.hybrid_update_info_entry

    out: HybridUpdateInfoEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.hybrid_update_info_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> HybridUpdateInfoEntries:
    import capo_directory_service.types.hybrid_update_info_entry

    out: HybridUpdateInfoEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.hybrid_update_info_entry._deserialize_cbor(
                item
            )
        )
    return out
