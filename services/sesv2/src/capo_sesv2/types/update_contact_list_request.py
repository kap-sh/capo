"""Generated from Smithy shape ``com.amazonaws.sesv2#UpdateContactListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attributes_schema
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.description
    import capo_sesv2.types.topics


class UpdateContactListRequest(TypedDict, closed=True):
    contact_list_name: "capo_sesv2.types.contact_list_name.ContactListName"
    """<p>The name of the contact list.</p>"""
    topics: NotRequired["capo_sesv2.types.topics.Topics"]
    """<p>An interest group, theme, or label within a list. A contact list can have multiple topics.</p>"""
    description: NotRequired["capo_sesv2.types.description.Description"]
    """<p>A description of what the contact list is about.</p>"""
    attributes_schema: NotRequired[
        "capo_sesv2.types.contact_attributes_schema.ContactAttributesSchema"
    ]
    r"""<p>The contact attributes schema of the contact list. The schema maps each attribute name to its type.</p> <ul> <li> <p>If you don't specify this value, Amazon SES API v2 doesn't change the schema.</p> </li> <li> <p>If you specify a map, it replaces the schema of the contact list. A map with the same names and types as the current schema doesn't change the schema.</p> </li> <li> <p>If you specify an empty map, Amazon SES API v2 removes the schema from the contact list.</p> </li> </ul> <p>An attribute that you add, or whose type you change, is <code>PENDING</code> until Amazon SES API v2 indexes the existing contacts of the contact list. You can't use a <code>PENDING</code> attribute in a <code>ListContacts</code> filter. While any attribute is <code>PENDING</code>, a request that changes the schema fails with a <code>ConcurrentModificationException</code>.</p> <p>Adding a schema to a contact list that already has contacts doesn't change those contacts.</p> <p>The schema can have a maximum of 20 attributes. An attribute name can have from 1 to 64 characters. It can't contain spaces or other separator characters, control or format characters, private-use or unassigned characters, or a dollar sign ($). It can't start with <code>ses:</code>. An attribute can't be named <code>*</code>, because <code>ListContacts</code> reserves that name in <code>AttributesToGet</code>. Each type must be <code>STRING</code>, <code>NUMBER</code>, <code>BOOLEAN</code>, or <code>DATE</code>. Amazon SES API v2 rejects a schema that doesn't meet these requirements with a <code>BadRequestException</code>.</p> <p>In an attribute name, a period (.) separates nesting levels. For example, <code>address.city</code> names the <code>city</code> value inside <code>address</code>, written as <code>{"address": {"city": ...}}</code>. A name can have at most 5 levels, a level can't be empty or contain <code>[</code>, <code>]</code>, or <code>\</code>, and a level can't have whitespace at its start or end. In a schema, a name can't also be the parent of another name, such as <code>address</code> together with <code>address.city</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateContactListRequest) -> dict:
    out: dict = {}
    if "topics" in value:
        import capo_sesv2.types.topics

        out["Topics"] = capo_sesv2.types.topics.serialize_json(value["topics"])
    if "description" in value:
        out["Description"] = value["description"]
    if "attributes_schema" in value:
        import capo_sesv2.types.contact_attributes_schema

        out["AttributesSchema"] = (
            capo_sesv2.types.contact_attributes_schema.serialize_json(
                value["attributes_schema"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateContactListRequest:
    out: UpdateContactListRequest = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    else:
        out["contact_list_name"] = ""
    if data.get("Topics") is not None:
        import capo_sesv2.types.topics

        out["topics"] = capo_sesv2.types.topics.deserialize_json(data["Topics"])
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AttributesSchema") is not None:
        import capo_sesv2.types.contact_attributes_schema

        out["attributes_schema"] = (
            capo_sesv2.types.contact_attributes_schema.deserialize_json(
                data["AttributesSchema"]
            )
        )
    return out
