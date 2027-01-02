"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBShardGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_shard_group_identifier
    import capo_rds.types.double_optional
    import capo_rds.types.integer_optional


class ModifyDBShardGroupMessage(TypedDict, closed=True):
    db_shard_group_identifier: NotRequired[
        "capo_rds.types.db_shard_group_identifier.DBShardGroupIdentifier"
    ]
    """<p>The name of the DB shard group to modify.</p>"""
    max_acu: NotRequired["capo_rds.types.double_optional.DoubleOptional"]
    """<p>The maximum capacity of the DB shard group in Aurora capacity units (ACUs).</p>"""
    min_acu: NotRequired["capo_rds.types.double_optional.DoubleOptional"]
    """<p>The minimum capacity of the DB shard group in Aurora capacity units (ACUs).</p>"""
    compute_redundancy: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>Specifies whether to create standby DB shard groups for the DB shard group. Valid values are the following:</p> <ul> <li> <p>0 - Creates a DB shard group without a standby DB shard group. This is the default value.</p> </li> <li> <p>1 - Creates a DB shard group with a standby DB shard group in a different Availability Zone (AZ).</p> </li> <li> <p>2 - Creates a DB shard group with two standby DB shard groups in two different AZs.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBShardGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_shard_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBShardGroupIdentifier",
                str(value["db_shard_group_identifier"]),
            )
        )
    if "max_acu" in value:
        pairs.append(
            (
                f"{key_prefix}MaxACU",
                (
                    "NaN"
                    if value["max_acu"] != value["max_acu"]
                    else "Infinity"
                    if value["max_acu"] == float("inf")
                    else "-Infinity"
                    if value["max_acu"] == float("-inf")
                    else str(value["max_acu"])
                ),
            )
        )
    if "min_acu" in value:
        pairs.append(
            (
                f"{key_prefix}MinACU",
                (
                    "NaN"
                    if value["min_acu"] != value["min_acu"]
                    else "Infinity"
                    if value["min_acu"] == float("inf")
                    else "-Infinity"
                    if value["min_acu"] == float("-inf")
                    else str(value["min_acu"])
                ),
            )
        )
    if "compute_redundancy" in value:
        pairs.append(
            (f"{key_prefix}ComputeRedundancy", str(value["compute_redundancy"]))
        )
