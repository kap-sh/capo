"""Generated from Smithy shape ``com.amazonaws.textract#LineItemFields``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.expense_field_list


class LineItemFields(TypedDict, closed=True):
    line_item_expense_fields: NotRequired[
        "capo_textract.types.expense_field_list.ExpenseFieldList"
    ]
    """<p>ExpenseFields used to show information from detected lines on a table.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LineItemFields:
    out: LineItemFields = {}  # type: ignore[typeddict-item]
    if data.get("LineItemExpenseFields") is not None:
        import capo_textract.types.expense_field_list

        out["line_item_expense_fields"] = (
            capo_textract.types.expense_field_list._deserialize_aws_json_1_1(
                data["LineItemExpenseFields"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LineItemFields:
    out: LineItemFields = {}  # type: ignore[typeddict-item]
    if data.get("LineItemExpenseFields") is not None:
        import capo_textract.types.expense_field_list

        out["line_item_expense_fields"] = (
            capo_textract.types.expense_field_list._deserialize_cbor(
                data["LineItemExpenseFields"]
            )
        )
    return out
