"""Generated from Smithy shape ``com.amazonaws.odb#ListAutonomousDatabaseRefreshableClonesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_refreshable_clone_list


class ListAutonomousDatabaseRefreshableClonesOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    autonomous_database_refreshable_clones: "capo_odb.types.autonomous_database_refreshable_clone_list.AutonomousDatabaseRefreshableCloneList"
    """<p>The list of refreshable clones for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: ListAutonomousDatabaseRefreshableClonesOutput,
) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_odb.types.autonomous_database_refreshable_clone_list

    out["autonomousDatabaseRefreshableClones"] = (
        capo_odb.types.autonomous_database_refreshable_clone_list.serialize_aws_json_1_0(
            value["autonomous_database_refreshable_clones"]
        )
    )
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> ListAutonomousDatabaseRefreshableClonesOutput:
    out: ListAutonomousDatabaseRefreshableClonesOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("autonomousDatabaseRefreshableClones") is not None:
        import capo_odb.types.autonomous_database_refreshable_clone_list

        out["autonomous_database_refreshable_clones"] = (
            capo_odb.types.autonomous_database_refreshable_clone_list.deserialize_aws_json_1_0(
                data["autonomousDatabaseRefreshableClones"]
            )
        )
    else:
        out["autonomous_database_refreshable_clones"] = []
    return out
