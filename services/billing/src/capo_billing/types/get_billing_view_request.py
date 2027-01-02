"""Generated from Smithy shape ``com.amazonaws.billing#GetBillingViewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billing.types.billing_view_arn


class GetBillingViewRequest(TypedDict, closed=True):
    arn: "capo_billing.types.billing_view_arn.BillingViewArn"
    """<p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetBillingViewRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
