"""Generated from Smithy shape ``com.amazonaws.workspaces#OperatingSystem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.operating_system_type


class OperatingSystem(TypedDict, closed=True):
    type: NotRequired["capo_workspaces.types.operating_system_type.OperatingSystemType"]
    """<p>The operating system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OperatingSystem:
    out: OperatingSystem = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_workspaces.types.operating_system_type

        out["type"] = (
            capo_workspaces.types.operating_system_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OperatingSystem:
    out: OperatingSystem = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_workspaces.types.operating_system_type

        out["type"] = capo_workspaces.types.operating_system_type._deserialize_cbor(
            data["Type"]
        )
    return out
