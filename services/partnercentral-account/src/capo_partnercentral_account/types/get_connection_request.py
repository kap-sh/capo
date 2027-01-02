"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.connection_id


class GetConnectionRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog identifier where the connection exists.</p>"""
    identifier: "capo_partnercentral_account.types.connection_id.ConnectionId"
    """<p>The unique identifier of the connection to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetConnectionRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    return out
