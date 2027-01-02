"""Generated from Smithy shape ``com.amazonaws.mgn#AssociateSourceServersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.application_id
    import capo_mgn.types.associate_source_servers_request_source_server_i_ds


class AssociateSourceServersRequest(TypedDict, closed=True):
    application_id: "capo_mgn.types.application_id.ApplicationID"
    """<p>Application ID.</p>"""
    source_server_i_ds: "capo_mgn.types.associate_source_servers_request_source_server_i_ds.AssociateSourceServersRequestSourceServerIDs"
    """<p>Source server IDs list.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateSourceServersRequest) -> dict:
    out: dict = {}
    out["applicationID"] = value["application_id"]
    import capo_mgn.types.associate_source_servers_request_source_server_i_ds

    out["sourceServerIDs"] = (
        capo_mgn.types.associate_source_servers_request_source_server_i_ds._serialize_json(
            value["source_server_i_ds"]
        )
    )
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
