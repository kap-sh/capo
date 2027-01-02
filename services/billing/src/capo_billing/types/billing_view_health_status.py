"""Generated from Smithy shape ``com.amazonaws.billing#BillingViewHealthStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billing.types.billing_view_status
    import capo_billing.types.billing_view_status_reasons


class BillingViewHealthStatus(TypedDict, closed=True):
    status_code: NotRequired["capo_billing.types.billing_view_status.BillingViewStatus"]
    """<p>The current health status code of the billing view.</p>"""
    status_reasons: NotRequired[
        "capo_billing.types.billing_view_status_reasons.BillingViewStatusReasons"
    ]
    """<p>A list of reasons explaining the current health status, if applicable.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BillingViewHealthStatus:
    out: BillingViewHealthStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        import capo_billing.types.billing_view_status

        out["status_code"] = (
            capo_billing.types.billing_view_status._deserialize_aws_json_1_0(
                data["statusCode"]
            )
        )
    if data.get("statusReasons") is not None:
        import capo_billing.types.billing_view_status_reasons

        out["status_reasons"] = (
            capo_billing.types.billing_view_status_reasons._deserialize_aws_json_1_0(
                data["statusReasons"]
            )
        )
    return out
