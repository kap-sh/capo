"""Generated from Smithy shape ``com.amazonaws.fsx#StartMisconfiguredStateRecoveryResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system


class StartMisconfiguredStateRecoveryResponse(TypedDict, closed=True):
    file_system: NotRequired["capo_fsx.types.file_system.FileSystem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartMisconfiguredStateRecoveryResponse:
    out: StartMisconfiguredStateRecoveryResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileSystem") is not None:
        import capo_fsx.types.file_system

        out["file_system"] = capo_fsx.types.file_system._deserialize_aws_json_1_1(
            data["FileSystem"]
        )
    return out


def _redact_sensitive(value: StartMisconfiguredStateRecoveryResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_system" in value:
        import capo_fsx.types.file_system

        out["file_system"] = capo_fsx.types.file_system._redact_sensitive(
            value["file_system"]
        )
    return out
