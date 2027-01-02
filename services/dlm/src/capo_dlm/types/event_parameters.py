"""Generated from Smithy shape ``com.amazonaws.dlm#EventParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.description_regex
    import capo_dlm.types.event_type_values
    import capo_dlm.types.snapshot_owner_list


class EventParameters(TypedDict, closed=True):
    event_type: NotRequired["capo_dlm.types.event_type_values.EventTypeValues"]
    """<p>The type of event. Currently, only snapshot sharing events are supported.</p>"""
    snapshot_owner: NotRequired["capo_dlm.types.snapshot_owner_list.SnapshotOwnerList"]
    """<p>The IDs of the Amazon Web Services accounts that can trigger policy by sharing snapshots with your account. The policy only runs if one of the specified Amazon Web Services accounts shares a snapshot with your account.</p>"""
    description_regex: NotRequired["capo_dlm.types.description_regex.DescriptionRegex"]
    """<p>The snapshot description that can trigger the policy. The description pattern is specified using a regular expression. The policy runs only if a snapshot with a description that matches the specified pattern is shared with your account.</p> <p>For example, specifying <code>^.*Created for policy: policy-1234567890abcdef0.*$</code> configures the policy to run only if snapshots created by policy <code>policy-1234567890abcdef0</code> are shared with your account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventParameters) -> dict:
    out: dict = {}
    if "event_type" in value:
        import capo_dlm.types.event_type_values

        out["EventType"] = capo_dlm.types.event_type_values._serialize_json(
            value["event_type"]
        )
    if "snapshot_owner" in value:
        import capo_dlm.types.snapshot_owner_list

        out["SnapshotOwner"] = capo_dlm.types.snapshot_owner_list._serialize_json(
            value["snapshot_owner"]
        )
    if "description_regex" in value:
        out["DescriptionRegex"] = value["description_regex"]
    return out


def _deserialize_json(data: dict) -> EventParameters:
    out: EventParameters = {}  # type: ignore[typeddict-item]
    if data.get("EventType") is not None:
        import capo_dlm.types.event_type_values

        out["event_type"] = capo_dlm.types.event_type_values._deserialize_json(
            data["EventType"]
        )
    if data.get("SnapshotOwner") is not None:
        import capo_dlm.types.snapshot_owner_list

        out["snapshot_owner"] = capo_dlm.types.snapshot_owner_list._deserialize_json(
            data["SnapshotOwner"]
        )
    if data.get("DescriptionRegex") is not None:
        out["description_regex"] = data["DescriptionRegex"]
    return out
