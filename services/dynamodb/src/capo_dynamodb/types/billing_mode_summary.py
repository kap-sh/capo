"""Generated from Smithy shape ``com.amazonaws.dynamodb#BillingModeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.billing_mode
    import capo_dynamodb.types.date


class BillingModeSummary(TypedDict, closed=True):
    billing_mode: NotRequired["capo_dynamodb.types.billing_mode.BillingMode"]
    """<p>Controls how you are charged for read and write throughput and how you manage capacity. This setting can be changed later.</p> <ul> <li> <p> <code>PROVISIONED</code> - Sets the read/write capacity mode to <code>PROVISIONED</code>. We recommend using <code>PROVISIONED</code> for predictable workloads.</p> </li> <li> <p> <code>PAY_PER_REQUEST</code> - Sets the read/write capacity mode to <code>PAY_PER_REQUEST</code>. We recommend using <code>PAY_PER_REQUEST</code> for unpredictable workloads. </p> </li> </ul>"""
    last_update_to_pay_per_request_date_time: NotRequired[
        "capo_dynamodb.types.date.Date"
    ]
    """<p>Represents the time when <code>PAY_PER_REQUEST</code> was last set as the read/write capacity mode.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BillingModeSummary:
    out: BillingModeSummary = {}  # type: ignore[typeddict-item]
    if data.get("BillingMode") is not None:
        import capo_dynamodb.types.billing_mode

        out["billing_mode"] = (
            capo_dynamodb.types.billing_mode._deserialize_aws_json_1_0(
                data["BillingMode"]
            )
        )
    if data.get("LastUpdateToPayPerRequestDateTime") is not None:
        import capo_dynamodb.types.date

        out["last_update_to_pay_per_request_date_time"] = (
            capo_dynamodb.types.date._deserialize_aws_json_1_0(
                data["LastUpdateToPayPerRequestDateTime"]
            )
        )
    return out
