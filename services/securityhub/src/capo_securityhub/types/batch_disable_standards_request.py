"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchDisableStandardsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.standards_subscription_arns


class BatchDisableStandardsRequest(TypedDict, closed=True):
    standards_subscription_arns: NotRequired[
        "capo_securityhub.types.standards_subscription_arns.StandardsSubscriptionArns"
    ]
    """<p>The ARNs of the standards subscriptions to disable.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDisableStandardsRequest) -> dict:
    out: dict = {}
    if "standards_subscription_arns" in value:
        import capo_securityhub.types.standards_subscription_arns

        out["StandardsSubscriptionArns"] = (
            capo_securityhub.types.standards_subscription_arns._serialize_json(
                value["standards_subscription_arns"]
            )
        )
    return out
