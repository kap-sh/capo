"""Generated from Smithy shape ``com.amazonaws.mgn#ListRemoteSourceActionsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.remote_source_action_i_ds_filter


class ListRemoteSourceActionsRequestFilters(TypedDict, closed=True):
    remote_source_action_i_ds: NotRequired[
        "capo_mgn.types.remote_source_action_i_ds_filter.RemoteSourceActionIDsFilter"
    ]
    """<p>A list of source action IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRemoteSourceActionsRequestFilters) -> dict:
    out: dict = {}
    if "remote_source_action_i_ds" in value:
        import capo_mgn.types.remote_source_action_i_ds_filter

        out["remoteSourceActionIDs"] = (
            capo_mgn.types.remote_source_action_i_ds_filter._serialize_json(
                value["remote_source_action_i_ds"]
            )
        )
    return out
