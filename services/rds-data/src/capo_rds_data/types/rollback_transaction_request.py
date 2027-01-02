"""Generated from Smithy shape ``com.amazonaws.rdsdata#RollbackTransactionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.arn
    import capo_rds_data.types.id


class RollbackTransactionRequest(TypedDict, closed=True):
    resource_arn: "capo_rds_data.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster.</p>"""
    secret_arn: "capo_rds_data.types.arn.Arn"
    """<p>The name or ARN of the secret that enables access to the DB cluster.</p>"""
    transaction_id: "capo_rds_data.types.id.Id"
    """<p>The identifier of the transaction to roll back.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RollbackTransactionRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["secretArn"] = value["secret_arn"]
    out["transactionId"] = value["transaction_id"]
    return out
