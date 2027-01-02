"""Generated from Smithy shape ``com.amazonaws.billingconductor#DeleteCustomLineItemOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_arn


class DeleteCustomLineItemOutput(TypedDict, closed=True):
    arn: NotRequired[
        "capo_billingconductor.types.custom_line_item_arn.CustomLineItemArn"
    ]
    """<p>The ARN of the deleted custom line item. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteCustomLineItemOutput:
    out: DeleteCustomLineItemOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
