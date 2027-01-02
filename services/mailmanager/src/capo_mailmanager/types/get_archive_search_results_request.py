"""Generated from Smithy shape ``com.amazonaws.mailmanager#GetArchiveSearchResultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.search_id


class GetArchiveSearchResultsRequest(TypedDict, closed=True):
    search_id: "capo_mailmanager.types.search_id.SearchId"
    """<p>The identifier of the completed search job.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetArchiveSearchResultsRequest) -> dict:
    out: dict = {}
    out["SearchId"] = value["search_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetArchiveSearchResultsRequest) -> dict:
    out: dict = {}
    out["SearchId"] = value["search_id"]
    return out
