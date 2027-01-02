"""Generated from Smithy shape ``com.amazonaws.opensearch#AutoTuneStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.auto_tune_state
    import capo_opensearch.types.boolean
    import capo_opensearch.types.string
    import capo_opensearch.types.u_int_value
    import capo_opensearch.types.update_timestamp


class AutoTuneStatus(TypedDict, closed=True):
    creation_date: "capo_opensearch.types.update_timestamp.UpdateTimestamp"
    """<p>Date and time when Auto-Tune was enabled for the domain.</p>"""
    update_date: "capo_opensearch.types.update_timestamp.UpdateTimestamp"
    """<p>Date and time when the Auto-Tune options were last updated for the domain.</p>"""
    update_version: "capo_opensearch.types.u_int_value.UIntValue"
    """<p>The latest version of the Auto-Tune options.</p>"""
    state: "capo_opensearch.types.auto_tune_state.AutoTuneState"
    """<p>The current state of Auto-Tune on the domain.</p>"""
    error_message: NotRequired["capo_opensearch.types.string.String"]
    """<p>Any errors that occurred while enabling or disabling Auto-Tune.</p>"""
    pending_deletion: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Indicates whether the domain is being deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoTuneStatus:
    out: AutoTuneStatus = {}  # type: ignore[typeddict-item]
    if data.get("CreationDate") is not None:
        import capo_opensearch.types.update_timestamp

        out["creation_date"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["CreationDate"]
        )
    else:
        import datetime

        out["creation_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("UpdateDate") is not None:
        import capo_opensearch.types.update_timestamp

        out["update_date"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["UpdateDate"]
        )
    else:
        import datetime

        out["update_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("UpdateVersion") is not None:
        out["update_version"] = data["UpdateVersion"]
    else:
        out["update_version"] = 0
    if data.get("State") is not None:
        import capo_opensearch.types.auto_tune_state

        out["state"] = capo_opensearch.types.auto_tune_state._deserialize_json(
            data["State"]
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_opensearch.types.auto_tune_state.AutoTuneState", ""
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("PendingDeletion") is not None:
        out["pending_deletion"] = data["PendingDeletion"]
    return out
