"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListNodesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_node_list_member_list


class ListNodesOutput(TypedDict, closed=True):
    nodes: "capo_backup_external.types.appliance_node_list_member_list.ApplianceNodeListMemberList"
    """The list of nodes belonging to the appliance."""
    next_token: NotRequired["str"]
    """The token to use to retrieve the next page of results. If there are no additional results, this value is not returned."""


# --- restJson1 ser/de ---
def serialize_json(value: ListNodesOutput) -> dict:
    out: dict = {}
    import capo_backup_external.types.appliance_node_list_member_list

    out["Nodes"] = (
        capo_backup_external.types.appliance_node_list_member_list.serialize_json(
            value["nodes"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListNodesOutput:
    out: ListNodesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Nodes") is not None:
        import capo_backup_external.types.appliance_node_list_member_list

        out["nodes"] = (
            capo_backup_external.types.appliance_node_list_member_list.deserialize_json(
                data["Nodes"]
            )
        )
    else:
        out["nodes"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
