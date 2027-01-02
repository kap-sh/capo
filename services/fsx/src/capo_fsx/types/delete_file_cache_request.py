"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.file_cache_id


class DeleteFileCacheRequest(TypedDict, closed=True):
    file_cache_id: NotRequired["capo_fsx.types.file_cache_id.FileCacheId"]
    """<p>The ID of the cache that's being deleted.</p>"""
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFileCacheRequest) -> dict:
    out: dict = {}
    if "file_cache_id" in value:
        out["FileCacheId"] = value["file_cache_id"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    return out
