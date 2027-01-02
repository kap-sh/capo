"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedDataTransferTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.supported_data_transfer_type

SupportedDataTransferTypeList: TypeAlias = list[
    "capo_appflow.types.supported_data_transfer_type.SupportedDataTransferType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedDataTransferTypeList:
    import capo_appflow.types.supported_data_transfer_type

    out: SupportedDataTransferTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appflow.types.supported_data_transfer_type._deserialize_json(item)
        )
    return out
