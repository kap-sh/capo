"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeHybridADUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.hybrid_update_type
    import capo_directory_service.types.next_token


class DescribeHybridADUpdateRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The identifier of the hybrid directory for which to retrieve update information.</p>"""
    update_type: NotRequired[
        "capo_directory_service.types.hybrid_update_type.HybridUpdateType"
    ]
    """<p>The type of update activities to retrieve. Valid values include <code>SelfManagedInstances</code> and <code>HybridAdministratorAccount</code>.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>The pagination token from a previous request to <a>DescribeHybridADUpdate</a>. Pass null if this is the first request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeHybridADUpdateRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "update_type" in value:
        import capo_directory_service.types.hybrid_update_type

        out["UpdateType"] = (
            capo_directory_service.types.hybrid_update_type._serialize_aws_json_1_1(
                value["update_type"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeHybridADUpdateRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "update_type" in value:
        import capo_directory_service.types.hybrid_update_type

        out["UpdateType"] = (
            capo_directory_service.types.hybrid_update_type._serialize_cbor(
                value["update_type"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
