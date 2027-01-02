"""Generated from Smithy shape ``com.amazonaws.mgn#ChangeServerLifeCycleStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.change_server_life_cycle_state_source_server_lifecycle
    import capo_mgn.types.source_server_id


class ChangeServerLifeCycleStateRequest(TypedDict, closed=True):
    source_server_id: "capo_mgn.types.source_server_id.SourceServerID"
    """<p>The request to change the source server migration lifecycle state by source server ID.</p>"""
    life_cycle: "capo_mgn.types.change_server_life_cycle_state_source_server_lifecycle.ChangeServerLifeCycleStateSourceServerLifecycle"
    """<p>The request to change the source server migration lifecycle state.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>The request to change the source server migration account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChangeServerLifeCycleStateRequest) -> dict:
    out: dict = {}
    out["sourceServerID"] = value["source_server_id"]
    import capo_mgn.types.change_server_life_cycle_state_source_server_lifecycle

    out["lifeCycle"] = (
        capo_mgn.types.change_server_life_cycle_state_source_server_lifecycle._serialize_json(
            value["life_cycle"]
        )
    )
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
