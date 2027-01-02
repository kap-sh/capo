"""Generated from Smithy shape ``com.amazonaws.textract#ExpenseGroupPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.expense_group_property

ExpenseGroupPropertyList: TypeAlias = list[
    "capo_textract.types.expense_group_property.ExpenseGroupProperty"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExpenseGroupPropertyList:
    import capo_textract.types.expense_group_property

    out: ExpenseGroupPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.expense_group_property._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExpenseGroupPropertyList:
    import capo_textract.types.expense_group_property

    out: ExpenseGroupPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.expense_group_property._deserialize_cbor(item))
    return out
