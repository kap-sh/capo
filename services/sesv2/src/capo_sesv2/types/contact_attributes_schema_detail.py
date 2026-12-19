"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesSchemaDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_type
    import capo_sesv2.types.contact_attributes_schema_status


class ContactAttributesSchemaDetail(TypedDict, closed=True):
    type: "capo_sesv2.types.contact_attribute_type.ContactAttributeType"
    """<p>The type of the attribute: <code>STRING</code>, <code>NUMBER</code>, <code>BOOLEAN</code>, or <code>DATE</code>.</p>"""
    status: "capo_sesv2.types.contact_attributes_schema_status.ContactAttributesSchemaStatus"
    """<p>The status of the attribute. The following are the possible values:</p> <ul> <li> <p> <code>PENDING</code> – Amazon SES API v2 is indexing the existing contacts of the contact list for this attribute. You can't filter contacts by the attribute yet.</p> </li> <li> <p> <code>ACTIVE</code> – You can filter contacts by the attribute.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributesSchemaDetail) -> dict:
    out: dict = {}
    import capo_sesv2.types.contact_attribute_type

    out["Type"] = capo_sesv2.types.contact_attribute_type.serialize_json(value["type"])
    import capo_sesv2.types.contact_attributes_schema_status

    out["Status"] = capo_sesv2.types.contact_attributes_schema_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> ContactAttributesSchemaDetail:
    out: ContactAttributesSchemaDetail = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_sesv2.types.contact_attribute_type

        out["type"] = capo_sesv2.types.contact_attribute_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_sesv2.types.contact_attribute_type.ContactAttributeType", ""
        )
    if data.get("Status") is not None:
        import capo_sesv2.types.contact_attributes_schema_status

        out["status"] = (
            capo_sesv2.types.contact_attributes_schema_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_sesv2.types.contact_attributes_schema_status.ContactAttributesSchemaStatus",
            "",
        )
    return out
