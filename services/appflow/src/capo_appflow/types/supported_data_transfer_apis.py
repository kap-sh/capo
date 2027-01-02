"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedDataTransferApis``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.data_transfer_api

SupportedDataTransferApis: TypeAlias = list[
    "capo_appflow.types.data_transfer_api.DataTransferApi"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedDataTransferApis:
    import capo_appflow.types.data_transfer_api

    out: SupportedDataTransferApis = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.data_transfer_api._deserialize_json(item))
    return out
