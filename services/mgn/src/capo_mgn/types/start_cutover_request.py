"""Generated from Smithy shape ``com.amazonaws.mgn#StartCutoverRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.start_cutover_request_source_server_i_ds
    import capo_mgn.types.tags_map


class StartCutoverRequest(TypedDict, closed=True):
    source_server_i_ds: "capo_mgn.types.start_cutover_request_source_server_i_ds.StartCutoverRequestSourceServerIDs"
    """<p>Start Cutover by Source Server IDs.</p>"""
    tags: NotRequired["capo_mgn.types.tags_map.TagsMap"]
    """<p>Start Cutover by Tags.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Start Cutover by Account IDs</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartCutoverRequest) -> dict:
    out: dict = {}
    import capo_mgn.types.start_cutover_request_source_server_i_ds

    out["sourceServerIDs"] = (
        capo_mgn.types.start_cutover_request_source_server_i_ds._serialize_json(
            value["source_server_i_ds"]
        )
    )
    if "tags" in value:
        import capo_mgn.types.tags_map

        out["tags"] = capo_mgn.types.tags_map._serialize_json(value["tags"])
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out


def _redact_sensitive(value: StartCutoverRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
