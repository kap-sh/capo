"""Generated from Smithy shape ``com.amazonaws.budgets#SpendGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.spend_group

SpendGroupList: TypeAlias = list["capo_budgets.types.spend_group.SpendGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SpendGroupList:
    import capo_budgets.types.spend_group

    out: SpendGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.spend_group._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: SpendGroupList) -> list[Any]:
    import capo_budgets.types.spend_group

    return [capo_budgets.types.spend_group._redact_sensitive(item) for item in value]
