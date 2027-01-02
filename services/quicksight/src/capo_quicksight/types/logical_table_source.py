"""Generated from Smithy shape ``com.amazonaws.quicksight#LogicalTableSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.join_instruction
    import capo_quicksight.types.physical_table_id


class LogicalTableSource(TypedDict, closed=True):
    join_instruction: NotRequired[
        "capo_quicksight.types.join_instruction.JoinInstruction"
    ]
    """<p>Specifies the result of a join of two logical tables.</p>"""
    physical_table_id: NotRequired[
        "capo_quicksight.types.physical_table_id.PhysicalTableId"
    ]
    """<p>Physical table ID.</p>"""
    data_set_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Number (ARN) of the parent dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogicalTableSource) -> dict:
    out: dict = {}
    if "join_instruction" in value:
        import capo_quicksight.types.join_instruction

        out["JoinInstruction"] = capo_quicksight.types.join_instruction._serialize_json(
            value["join_instruction"]
        )
    if "physical_table_id" in value:
        out["PhysicalTableId"] = value["physical_table_id"]
    if "data_set_arn" in value:
        out["DataSetArn"] = value["data_set_arn"]
    return out


def _deserialize_json(data: dict) -> LogicalTableSource:
    out: LogicalTableSource = {}  # type: ignore[typeddict-item]
    if data.get("JoinInstruction") is not None:
        import capo_quicksight.types.join_instruction

        out["join_instruction"] = (
            capo_quicksight.types.join_instruction._deserialize_json(
                data["JoinInstruction"]
            )
        )
    if data.get("PhysicalTableId") is not None:
        out["physical_table_id"] = data["PhysicalTableId"]
    if data.get("DataSetArn") is not None:
        out["data_set_arn"] = data["DataSetArn"]
    return out
