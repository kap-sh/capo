"""Generated from Smithy shape ``com.amazonaws.mailmanager#StopArchiveSearchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.search_id


class StopArchiveSearchRequest(TypedDict, closed=True):
    search_id: "capo_mailmanager.types.search_id.SearchId"
    """<p>The identifier of the search job to stop.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StopArchiveSearchRequest) -> dict:
    out: dict = {}
    out["SearchId"] = value["search_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopArchiveSearchRequest) -> dict:
    out: dict = {}
    out["SearchId"] = value["search_id"]
    return out
