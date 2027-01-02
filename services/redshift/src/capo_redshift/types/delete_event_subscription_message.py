"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteEventSubscriptionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteEventSubscriptionMessage(TypedDict, closed=True):
    subscription_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the Amazon Redshift event notification subscription to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteEventSubscriptionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subscription_name" in value:
        pairs.append((f"{key_prefix}SubscriptionName", str(value["subscription_name"])))
