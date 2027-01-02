"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeSharedDirectoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.directory_ids
    import capo_directory_service.types.limit
    import capo_directory_service.types.next_token


class DescribeSharedDirectoriesRequest(TypedDict, closed=True):
    owner_directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>Returns the identifier of the directory in the directory owner account. </p>"""
    shared_directory_ids: NotRequired[
        "capo_directory_service.types.directory_ids.DirectoryIds"
    ]
    """<p>A list of identifiers of all shared directories in your account. </p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>The <code>DescribeSharedDirectoriesResult.NextToken</code> value from a previous call to <a>DescribeSharedDirectories</a>. Pass null if this is the first call. </p>"""
    limit: NotRequired["capo_directory_service.types.limit.Limit"]
    """<p>The number of shared directories to return in the response object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeSharedDirectoriesRequest) -> dict:
    out: dict = {}
    out["OwnerDirectoryId"] = value["owner_directory_id"]
    if "shared_directory_ids" in value:
        import capo_directory_service.types.directory_ids

        out["SharedDirectoryIds"] = (
            capo_directory_service.types.directory_ids._serialize_aws_json_1_1(
                value["shared_directory_ids"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeSharedDirectoriesRequest) -> dict:
    out: dict = {}
    out["OwnerDirectoryId"] = value["owner_directory_id"]
    if "shared_directory_ids" in value:
        import capo_directory_service.types.directory_ids

        out["SharedDirectoryIds"] = (
            capo_directory_service.types.directory_ids._serialize_cbor(
                value["shared_directory_ids"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out
