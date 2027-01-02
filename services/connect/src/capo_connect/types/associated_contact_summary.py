"""Generated from Smithy shape ``com.amazonaws.connect#AssociatedContactSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.channel
    import capo_connect.types.contact_id
    import capo_connect.types.contact_initiation_method
    import capo_connect.types.timestamp


class AssociatedContactSummary(TypedDict, closed=True):
    contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The identifier of the contact in this instance of Connect Customer. </p>"""
    contact_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the contact</p>"""
    initiation_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time this contact was initiated, in UTC time.</p>"""
    disconnect_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time that the customer endpoint disconnected from the current contact, in UTC time. In transfer scenarios, the DisconnectTimestamp of the previous contact indicates the date and time when that contact ended.</p>"""
    initial_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>If this contact is related to other contacts, this is the ID of the initial contact.</p>"""
    previous_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>If this contact is not the first contact, this is the ID of the previous contact.</p>"""
    related_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The contactId that is related to this contact.</p>"""
    initiation_method: NotRequired[
        "capo_connect.types.contact_initiation_method.ContactInitiationMethod"
    ]
    """<p>Indicates how the contact was initiated.</p>"""
    channel: NotRequired["capo_connect.types.channel.Channel"]
    """<p>How the contact reached your contact center.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedContactSummary:
    out: AssociatedContactSummary = {}  # type: ignore[typeddict-item]
    if data.get("ContactId") is not None:
        out["contact_id"] = data["ContactId"]
    if data.get("ContactArn") is not None:
        out["contact_arn"] = data["ContactArn"]
    if data.get("InitiationTimestamp") is not None:
        import capo_connect.types.timestamp

        out["initiation_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["InitiationTimestamp"]
        )
    if data.get("DisconnectTimestamp") is not None:
        import capo_connect.types.timestamp

        out["disconnect_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["DisconnectTimestamp"]
        )
    if data.get("InitialContactId") is not None:
        out["initial_contact_id"] = data["InitialContactId"]
    if data.get("PreviousContactId") is not None:
        out["previous_contact_id"] = data["PreviousContactId"]
    if data.get("RelatedContactId") is not None:
        out["related_contact_id"] = data["RelatedContactId"]
    if data.get("InitiationMethod") is not None:
        import capo_connect.types.contact_initiation_method

        out["initiation_method"] = (
            capo_connect.types.contact_initiation_method._deserialize_json(
                data["InitiationMethod"]
            )
        )
    if data.get("Channel") is not None:
        import capo_connect.types.channel

        out["channel"] = capo_connect.types.channel._deserialize_json(data["Channel"])
    return out
