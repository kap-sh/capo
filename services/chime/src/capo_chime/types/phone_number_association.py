"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumberAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.iso8601_timestamp
    import capo_chime.types.phone_number_association_name
    import capo_chime.types.string


class PhoneNumberAssociation(TypedDict, closed=True):
    value: NotRequired["capo_chime.types.string.String"]
    """<p>Contains the ID for the entity specified in Name.</p>"""
    name: NotRequired[
        "capo_chime.types.phone_number_association_name.PhoneNumberAssociationName"
    ]
    """<p>Defines the association with an Amazon Chime account ID, user ID, Amazon Chime Voice Connector ID, or Amazon Chime Voice Connector group ID.</p>"""
    associated_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The timestamp of the phone number association, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberAssociation:
    out: PhoneNumberAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Name") is not None:
        import capo_chime.types.phone_number_association_name

        out["name"] = capo_chime.types.phone_number_association_name._deserialize_json(
            data["Name"]
        )
    if data.get("AssociatedTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["associated_timestamp"] = (
            capo_chime.types.iso8601_timestamp._deserialize_json(
                data["AssociatedTimestamp"]
            )
        )
    return out
