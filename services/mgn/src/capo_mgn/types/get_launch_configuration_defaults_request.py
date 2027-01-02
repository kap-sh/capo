"""Generated from Smithy shape ``com.amazonaws.mgn#GetLaunchConfigurationDefaultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.source_server_id


class GetLaunchConfigurationDefaultsRequest(TypedDict, closed=True):
    source_server_id: "capo_mgn.types.source_server_id.SourceServerID"
    """<p>Request to get the launch configuration defaults by Source Server ID.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Request to get the launch configuration defaults by Account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLaunchConfigurationDefaultsRequest) -> dict:
    out: dict = {}
    out["sourceServerID"] = value["source_server_id"]
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
