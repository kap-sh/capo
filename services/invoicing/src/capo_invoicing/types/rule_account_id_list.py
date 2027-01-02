"""Generated from Smithy shape ``com.amazonaws.invoicing#RuleAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.account_id_string

RuleAccountIdList: TypeAlias = list[
    "capo_invoicing.types.account_id_string.AccountIdString"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleAccountIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> RuleAccountIdList:
    return [item for item in data if item is not None]
