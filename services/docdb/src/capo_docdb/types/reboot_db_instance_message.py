"""Generated from Smithy shape ``com.amazonaws.docdb#RebootDBInstanceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb.types.boolean_optional
    import capo_docdb.types.string


class RebootDBInstanceMessage(TypedDict, closed=True):
    db_instance_identifier: NotRequired["capo_docdb.types.string.String"]
    """<p>The instance identifier. This parameter is stored as a lowercase string.</p> <p>Constraints:</p> <ul> <li> <p>Must match the identifier of an existing <code>DBInstance</code>.</p> </li> </ul>"""
    force_failover: NotRequired["capo_docdb.types.boolean_optional.BooleanOptional"]
    """<p> When <code>true</code>, the reboot is conducted through a Multi-AZ failover. </p> <p>Constraint: You can't specify <code>true</code> if the instance is not configured for Multi-AZ.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RebootDBInstanceMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_instance_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBInstanceIdentifier", str(value["db_instance_identifier"]))
        )
    if "force_failover" in value:
        pairs.append(
            (
                f"{key_prefix}ForceFailover",
                "true" if value["force_failover"] else "false",
            )
        )
