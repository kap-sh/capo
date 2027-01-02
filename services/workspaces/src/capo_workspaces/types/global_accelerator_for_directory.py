"""Generated from Smithy shape ``com.amazonaws.workspaces#GlobalAcceleratorForDirectory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.aga_mode_for_directory_enum
    import capo_workspaces.types.aga_preferred_protocol_for_directory


class GlobalAcceleratorForDirectory(TypedDict, closed=True):
    mode: "capo_workspaces.types.aga_mode_for_directory_enum.AGAModeForDirectoryEnum"
    """<p>Indicates if Global Accelerator for directory is enabled or disabled.</p>"""
    preferred_protocol: NotRequired[
        "capo_workspaces.types.aga_preferred_protocol_for_directory.AGAPreferredProtocolForDirectory"
    ]
    """<p>Indicates the preferred protocol for Global Accelerator.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalAcceleratorForDirectory) -> dict:
    out: dict = {}
    import capo_workspaces.types.aga_mode_for_directory_enum

    out["Mode"] = (
        capo_workspaces.types.aga_mode_for_directory_enum._serialize_aws_json_1_1(
            value["mode"]
        )
    )
    if "preferred_protocol" in value:
        import capo_workspaces.types.aga_preferred_protocol_for_directory

        out["PreferredProtocol"] = (
            capo_workspaces.types.aga_preferred_protocol_for_directory._serialize_aws_json_1_1(
                value["preferred_protocol"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GlobalAcceleratorForDirectory:
    out: GlobalAcceleratorForDirectory = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_workspaces.types.aga_mode_for_directory_enum

        out["mode"] = (
            capo_workspaces.types.aga_mode_for_directory_enum._deserialize_aws_json_1_1(
                data["Mode"]
            )
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_workspaces.types.aga_mode_for_directory_enum.AGAModeForDirectoryEnum",
            "",
        )
    if data.get("PreferredProtocol") is not None:
        import capo_workspaces.types.aga_preferred_protocol_for_directory

        out["preferred_protocol"] = (
            capo_workspaces.types.aga_preferred_protocol_for_directory._deserialize_aws_json_1_1(
                data["PreferredProtocol"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GlobalAcceleratorForDirectory) -> dict:
    out: dict = {}
    import capo_workspaces.types.aga_mode_for_directory_enum

    out["Mode"] = capo_workspaces.types.aga_mode_for_directory_enum._serialize_cbor(
        value["mode"]
    )
    if "preferred_protocol" in value:
        import capo_workspaces.types.aga_preferred_protocol_for_directory

        out["PreferredProtocol"] = (
            capo_workspaces.types.aga_preferred_protocol_for_directory._serialize_cbor(
                value["preferred_protocol"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> GlobalAcceleratorForDirectory:
    out: GlobalAcceleratorForDirectory = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_workspaces.types.aga_mode_for_directory_enum

        out["mode"] = (
            capo_workspaces.types.aga_mode_for_directory_enum._deserialize_cbor(
                data["Mode"]
            )
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_workspaces.types.aga_mode_for_directory_enum.AGAModeForDirectoryEnum",
            "",
        )
    if data.get("PreferredProtocol") is not None:
        import capo_workspaces.types.aga_preferred_protocol_for_directory

        out["preferred_protocol"] = (
            capo_workspaces.types.aga_preferred_protocol_for_directory._deserialize_cbor(
                data["PreferredProtocol"]
            )
        )
    return out
