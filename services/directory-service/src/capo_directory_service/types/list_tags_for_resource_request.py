"""Generated from Smithy shape ``com.amazonaws.directoryservice#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.limit
    import capo_directory_service.types.next_token
    import capo_directory_service.types.resource_id


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_id: "capo_directory_service.types.resource_id.ResourceId"
    """<p>Identifier (ID) of the directory for which you want to retrieve tags.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>Reserved for future use.</p>"""
    limit: NotRequired["capo_directory_service.types.limit.Limit"]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out
