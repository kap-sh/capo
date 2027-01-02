"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateContactListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attributes_schema
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.description
    import capo_sesv2.types.tag_list
    import capo_sesv2.types.topics


class CreateContactListRequest(TypedDict, closed=True):
    contact_list_name: "capo_sesv2.types.contact_list_name.ContactListName"
    """<p>The name of the contact list.</p>"""
    topics: NotRequired["capo_sesv2.types.topics.Topics"]
    """<p>An interest group, theme, or label within a list. A contact list can have multiple topics.</p>"""
    description: NotRequired["capo_sesv2.types.description.Description"]
    """<p>A description of what the contact list is about.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>The tags associated with a contact list.</p>"""
    attributes_schema: NotRequired[
        "capo_sesv2.types.contact_attributes_schema.ContactAttributesSchema"
    ]
    r"""<p>The contact attributes schema of the contact list. The schema maps each attribute name to its type. If you don't specify a schema, or you specify an empty map, the contact list has no schema. Each attribute that you declare is <code>ACTIVE</code> as soon as the contact list is created.</p> <p>The schema can have a maximum of 20 attributes. An attribute name can have from 1 to 64 characters. It can't contain spaces or other separator characters, control or format characters, private-use or unassigned characters, or a dollar sign ($). It can't start with <code>ses:</code>. An attribute can't be named <code>*</code>, because <code>ListContacts</code> reserves that name in <code>AttributesToGet</code>. Each type must be <code>STRING</code>, <code>NUMBER</code>, <code>BOOLEAN</code>, or <code>DATE</code>. Amazon SES API v2 rejects a schema that doesn't meet these requirements with a <code>BadRequestException</code>.</p> <p>In an attribute name, a period (.) separates nesting levels. For example, <code>address.city</code> names the <code>city</code> value inside <code>address</code>, written as <code>{"address": {"city": ...}}</code>. A name can have at most 5 levels, a level can't be empty or contain <code>[</code>, <code>]</code>, or <code>\</code>, and a level can't have whitespace at its start or end. In a schema, a name can't also be the parent of another name, such as <code>address</code> together with <code>address.city</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateContactListRequest) -> dict:
    out: dict = {}
    out["ContactListName"] = value["contact_list_name"]
    if "topics" in value:
        import capo_sesv2.types.topics

        out["Topics"] = capo_sesv2.types.topics._serialize_json(value["topics"])
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_sesv2.types.tag_list

        out["Tags"] = capo_sesv2.types.tag_list._serialize_json(value["tags"])
    if "attributes_schema" in value:
        import capo_sesv2.types.contact_attributes_schema

        out["AttributesSchema"] = (
            capo_sesv2.types.contact_attributes_schema._serialize_json(
                value["attributes_schema"]
            )
        )
    return out
