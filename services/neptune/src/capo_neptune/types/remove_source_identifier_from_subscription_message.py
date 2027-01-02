"""Generated from Smithy shape ``com.amazonaws.neptune#RemoveSourceIdentifierFromSubscriptionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class RemoveSourceIdentifierFromSubscriptionMessage(TypedDict, closed=True):
    subscription_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the event notification subscription you want to remove a source identifier from.</p>"""
    source_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p> The source identifier to be removed from the subscription, such as the <b>DB instance identifier</b> for a DB instance or the name of a security group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveSourceIdentifierFromSubscriptionMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subscription_name" in value:
        pairs.append((f"{key_prefix}SubscriptionName", str(value["subscription_name"])))
    if "source_identifier" in value:
        pairs.append((f"{key_prefix}SourceIdentifier", str(value["source_identifier"])))
