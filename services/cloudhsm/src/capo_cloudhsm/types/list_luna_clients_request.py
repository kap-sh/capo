"""Generated from Smithy shape ``com.amazonaws.cloudhsm#ListLunaClientsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.pagination_token


class ListLunaClientsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudhsm.types.pagination_token.PaginationToken"]
    """<p>The <code>NextToken</code> value from a previous call to <code>ListLunaClients</code>. Pass null if this is the first call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListLunaClientsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
