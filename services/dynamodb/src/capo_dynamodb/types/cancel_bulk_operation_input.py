"""Generated from Smithy shape ``com.amazonaws.dynamodb#CancelBulkOperationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.bulk_operation_arn


class CancelBulkOperationInput(TypedDict, closed=True):
    bulk_operation_arn: "capo_dynamodb.types.bulk_operation_arn.BulkOperationArn"
    """<p>The Amazon Resource Name (ARN) of the bulk operation to cancel.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelBulkOperationInput) -> dict:
    out: dict = {}
    out["BulkOperationArn"] = value["bulk_operation_arn"]
    return out
