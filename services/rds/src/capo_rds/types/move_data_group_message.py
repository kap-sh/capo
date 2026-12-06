"""Generated from Smithy shape ``com.amazonaws.rds#MoveDataGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.move_data_group_operation


class MoveDataGroupMessage(TypedDict, closed=True):
    data_group_identifier: "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    """<p>The data group to move. You can specify:</p> <ul> <li> <p>The data group identifier.</p> </li> <li> <p>The data group ARN.</p> </li> </ul>"""
    move_operation: "capo_rds.types.move_data_group_operation.MoveDataGroupOperation"
    """<p>The move step to run.</p> <p>Valid Values:</p> <ul> <li> <p> <code>prepare-move</code> – Prepares the target DB cluster for the data group. The data group status changes to <code>preparing-for-move</code>, and then to <code>ready-to-move</code>.</p> </li> <li> <p> <code>execute-move</code> – Moves the data group to the target DB cluster. Specify the same <code>TargetDBClusterIdentifier</code> that you specified for <code>prepare-move</code>.</p> </li> <li> <p> <code>cancel-move</code> – Cancels a move before you execute it, when the data group status is <code>preparing-for-move</code> or <code>ready-to-move</code>. The data group returns to <code>active</code> on its current DB cluster. You can't cancel a move after the status is <code>move-in-progress</code>.</p> </li> </ul>"""
    target_db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster to move the data group to.</p> <p>Required for <code>prepare-move</code> and <code>execute-move</code>. For <code>execute-move</code>, specify the same DB cluster that you specified for <code>prepare-move</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: MoveDataGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
    )
    import capo_rds.types.move_data_group_operation

    capo_rds.types.move_data_group_operation.serialize_query(
        value["move_operation"], pairs, f"{key_prefix}MoveOperation"
    )
    if "target_db_cluster_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBClusterIdentifier",
                str(value["target_db_cluster_identifier"]),
            )
        )


def deserialize_query(el: Element) -> MoveDataGroupMessage:
    out: MoveDataGroupMessage = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    else:
        out["data_group_identifier"] = ""
    child_move_operation = el.find("MoveOperation")
    if child_move_operation is not None:
        import capo_rds.types.move_data_group_operation

        out["move_operation"] = (
            capo_rds.types.move_data_group_operation.deserialize_query(
                child_move_operation
            )
        )
    else:
        import typing

        out["move_operation"] = typing.cast(
            "capo_rds.types.move_data_group_operation.MoveDataGroupOperation", ""
        )
    child_target_db_cluster_identifier = el.find("TargetDBClusterIdentifier")
    if child_target_db_cluster_identifier is not None:
        out["target_db_cluster_identifier"] = str(
            child_target_db_cluster_identifier.text or ""
        )
    return out
