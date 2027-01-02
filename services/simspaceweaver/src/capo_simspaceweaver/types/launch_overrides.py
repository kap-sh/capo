"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#LaunchOverrides``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.launch_command_list


class LaunchOverrides(TypedDict, closed=True):
    launch_commands: NotRequired[
        "capo_simspaceweaver.types.launch_command_list.LaunchCommandList"
    ]
    """<p>App launch commands and command line parameters that override the launch command configured in the simulation schema.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LaunchOverrides) -> dict:
    out: dict = {}
    if "launch_commands" in value:
        import capo_simspaceweaver.types.launch_command_list

        out["LaunchCommands"] = (
            capo_simspaceweaver.types.launch_command_list._serialize_json(
                value["launch_commands"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LaunchOverrides:
    out: LaunchOverrides = {}  # type: ignore[typeddict-item]
    if data.get("LaunchCommands") is not None:
        import capo_simspaceweaver.types.launch_command_list

        out["launch_commands"] = (
            capo_simspaceweaver.types.launch_command_list._deserialize_json(
                data["LaunchCommands"]
            )
        )
    return out
