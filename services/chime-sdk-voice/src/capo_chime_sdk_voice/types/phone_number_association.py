"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.iso8601_timestamp
    import capo_chime_sdk_voice.types.phone_number_association_name
    import capo_chime_sdk_voice.types.string


class PhoneNumberAssociation(TypedDict, closed=True):
    value: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>Contains the ID for the entity specified in Name.</p>"""
    name: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_association_name.PhoneNumberAssociationName"
    ]
    """<p>Defines the association with an Amazon Chime SDK account ID, user ID, Voice Connector ID, or Voice Connector group ID.</p>"""
    associated_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The timestamp of the phone number association, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberAssociation:
    out: PhoneNumberAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Name") is not None:
        import capo_chime_sdk_voice.types.phone_number_association_name

        out["name"] = (
            capo_chime_sdk_voice.types.phone_number_association_name._deserialize_json(
                data["Name"]
            )
        )
    if data.get("AssociatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["associated_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["AssociatedTimestamp"]
            )
        )
    return out
