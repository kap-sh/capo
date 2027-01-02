"""Generated from Smithy shape ``com.amazonaws.appflow#SalesforceDataTransferApiList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.salesforce_data_transfer_api

SalesforceDataTransferApiList: TypeAlias = list[
    "capo_appflow.types.salesforce_data_transfer_api.SalesforceDataTransferApi"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SalesforceDataTransferApiList:
    import capo_appflow.types.salesforce_data_transfer_api

    out: SalesforceDataTransferApiList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appflow.types.salesforce_data_transfer_api._deserialize_json(item)
        )
    return out
