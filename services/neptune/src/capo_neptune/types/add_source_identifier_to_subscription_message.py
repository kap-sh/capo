"""Generated from Smithy shape ``com.amazonaws.neptune#AddSourceIdentifierToSubscriptionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class AddSourceIdentifierToSubscriptionMessage(TypedDict, closed=True):
    subscription_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the event notification subscription you want to add a source identifier to.</p>"""
    source_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The identifier of the event source to be added.</p> <p>Constraints:</p> <ul> <li> <p>If the source type is a DB instance, then a <code>DBInstanceIdentifier</code> must be supplied.</p> </li> <li> <p>If the source type is a DB security group, a <code>DBSecurityGroupName</code> must be supplied.</p> </li> <li> <p>If the source type is a DB parameter group, a <code>DBParameterGroupName</code> must be supplied.</p> </li> <li> <p>If the source type is a DB snapshot, a <code>DBSnapshotIdentifier</code> must be supplied.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddSourceIdentifierToSubscriptionMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subscription_name" in value:
        pairs.append((f"{key_prefix}SubscriptionName", str(value["subscription_name"])))
    if "source_identifier" in value:
        pairs.append((f"{key_prefix}SourceIdentifier", str(value["source_identifier"])))
