"""Generated from Smithy shape ``com.amazonaws.invoicing#BillSourceAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.account_id_string

BillSourceAccountList: TypeAlias = list[
    "capo_invoicing.types.account_id_string.AccountIdString"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillSourceAccountList:
    return [item for item in data if item is not None]
