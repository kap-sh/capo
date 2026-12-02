"""Generated from Smithy shape ``com.amazonaws.budgets#SpendGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.spend_group

SpendGroupList: TypeAlias = list["capo_budgets.types.spend_group.SpendGroup"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendGroupList) -> list:
    import capo_budgets.types.spend_group

    out: list = []
    for item in value:
        out.append(capo_budgets.types.spend_group.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SpendGroupList:
    import capo_budgets.types.spend_group

    out: SpendGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.spend_group.deserialize_aws_json_1_1(item))
    return out


def redact_sensitive(value: SpendGroupList) -> list[Any]:
    import capo_budgets.types.spend_group

    return [capo_budgets.types.spend_group.redact_sensitive(item) for item in value]
