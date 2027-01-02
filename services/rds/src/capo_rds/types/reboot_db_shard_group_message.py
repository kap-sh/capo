"""Generated from Smithy shape ``com.amazonaws.rds#RebootDBShardGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_shard_group_identifier


class RebootDBShardGroupMessage(TypedDict, closed=True):
    db_shard_group_identifier: NotRequired[
        "capo_rds.types.db_shard_group_identifier.DBShardGroupIdentifier"
    ]
    """<p>The name of the DB shard group to reboot.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RebootDBShardGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_shard_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBShardGroupIdentifier",
                str(value["db_shard_group_identifier"]),
            )
        )
