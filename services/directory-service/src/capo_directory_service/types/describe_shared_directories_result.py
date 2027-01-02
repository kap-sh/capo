"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeSharedDirectoriesResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.next_token
    import capo_directory_service.types.shared_directories


class DescribeSharedDirectoriesResult(TypedDict, closed=True):
    shared_directories: NotRequired[
        "capo_directory_service.types.shared_directories.SharedDirectories"
    ]
    """<p>A list of all shared directories in your account.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>If not null, token that indicates that more results are available. Pass this value for the <code>NextToken</code> parameter in a subsequent call to <a>DescribeSharedDirectories</a> to retrieve the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSharedDirectoriesResult:
    out: DescribeSharedDirectoriesResult = {}  # type: ignore[typeddict-item]
    if data.get("SharedDirectories") is not None:
        import capo_directory_service.types.shared_directories

        out["shared_directories"] = (
            capo_directory_service.types.shared_directories._deserialize_aws_json_1_1(
                data["SharedDirectories"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeSharedDirectoriesResult:
    out: DescribeSharedDirectoriesResult = {}  # type: ignore[typeddict-item]
    if data.get("SharedDirectories") is not None:
        import capo_directory_service.types.shared_directories

        out["shared_directories"] = (
            capo_directory_service.types.shared_directories._deserialize_cbor(
                data["SharedDirectories"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: DescribeSharedDirectoriesResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "shared_directories" in value:
        import capo_directory_service.types.shared_directories

        out["shared_directories"] = (
            capo_directory_service.types.shared_directories._redact_sensitive(
                value["shared_directories"]
            )
        )
    return out
