"""Generated from Smithy shape ``com.amazonaws.directoryservice#GetDirectoryLimitsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_limits


class GetDirectoryLimitsResult(TypedDict, closed=True):
    directory_limits: NotRequired[
        "capo_directory_service.types.directory_limits.DirectoryLimits"
    ]
    """<p>A <a>DirectoryLimits</a> object that contains the directory limits for the current Region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDirectoryLimitsResult:
    out: GetDirectoryLimitsResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryLimits") is not None:
        import capo_directory_service.types.directory_limits

        out["directory_limits"] = (
            capo_directory_service.types.directory_limits._deserialize_aws_json_1_1(
                data["DirectoryLimits"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetDirectoryLimitsResult:
    out: GetDirectoryLimitsResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryLimits") is not None:
        import capo_directory_service.types.directory_limits

        out["directory_limits"] = (
            capo_directory_service.types.directory_limits._deserialize_cbor(
                data["DirectoryLimits"]
            )
        )
    return out
