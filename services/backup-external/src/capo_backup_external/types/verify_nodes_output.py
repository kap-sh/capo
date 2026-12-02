"""Generated from Smithy shape ``com.amazonaws.backupexternal#VerifyNodesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.verified_appliance_node_list


class VerifyNodesOutput(TypedDict, closed=True):
    verified_nodes: "capo_backup_external.types.verified_appliance_node_list.VerifiedApplianceNodeList"
    """The verification results for the specified appliance nodes."""


# --- restJson1 ser/de ---
def serialize_json(value: VerifyNodesOutput) -> dict:
    out: dict = {}
    import capo_backup_external.types.verified_appliance_node_list

    out["VerifiedNodes"] = (
        capo_backup_external.types.verified_appliance_node_list.serialize_json(
            value["verified_nodes"]
        )
    )
    return out


def deserialize_json(data: dict) -> VerifyNodesOutput:
    out: VerifyNodesOutput = {}  # type: ignore[typeddict-item]
    if data.get("VerifiedNodes") is not None:
        import capo_backup_external.types.verified_appliance_node_list

        out["verified_nodes"] = (
            capo_backup_external.types.verified_appliance_node_list.deserialize_json(
                data["VerifiedNodes"]
            )
        )
    else:
        out["verified_nodes"] = []
    return out
