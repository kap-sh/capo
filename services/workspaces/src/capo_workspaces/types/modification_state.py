"""Generated from Smithy shape ``com.amazonaws.workspaces#ModificationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.modification_resource_enum
    import capo_workspaces.types.modification_state_enum


class ModificationState(TypedDict, closed=True):
    resource: NotRequired[
        "capo_workspaces.types.modification_resource_enum.ModificationResourceEnum"
    ]
    """<p>The WorkSpace property being modified.</p>"""
    state: NotRequired[
        "capo_workspaces.types.modification_state_enum.ModificationStateEnum"
    ]
    """<p>The modification state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModificationState:
    out: ModificationState = {}  # type: ignore[typeddict-item]
    if data.get("Resource") is not None:
        import capo_workspaces.types.modification_resource_enum

        out["resource"] = (
            capo_workspaces.types.modification_resource_enum._deserialize_aws_json_1_1(
                data["Resource"]
            )
        )
    if data.get("State") is not None:
        import capo_workspaces.types.modification_state_enum

        out["state"] = (
            capo_workspaces.types.modification_state_enum._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ModificationState:
    out: ModificationState = {}  # type: ignore[typeddict-item]
    if data.get("Resource") is not None:
        import capo_workspaces.types.modification_resource_enum

        out["resource"] = (
            capo_workspaces.types.modification_resource_enum._deserialize_cbor(
                data["Resource"]
            )
        )
    if data.get("State") is not None:
        import capo_workspaces.types.modification_state_enum

        out["state"] = capo_workspaces.types.modification_state_enum._deserialize_cbor(
            data["State"]
        )
    return out
