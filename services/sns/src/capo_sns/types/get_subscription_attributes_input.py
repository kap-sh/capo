"""Generated from Smithy shape ``com.amazonaws.sns#GetSubscriptionAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.subscription_arn


class GetSubscriptionAttributesInput(TypedDict, closed=True):
    subscription_arn: "capo_sns.types.subscription_arn.subscriptionARN"
    """<p>The ARN of the subscription whose properties you want to get.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetSubscriptionAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}SubscriptionArn", str(value["subscription_arn"])))
