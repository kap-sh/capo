"""Generated from Smithy shape ``com.amazonaws.sesv2#ListContactsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attributes_to_get
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.list_contacts_filter
    import capo_sesv2.types.max_items
    import capo_sesv2.types.next_token


class ListContactsRequest(TypedDict, closed=True):
    contact_list_name: "capo_sesv2.types.contact_list_name.ContactListName"
    """<p>The name of the contact list.</p>"""
    filter: NotRequired["capo_sesv2.types.list_contacts_filter.ListContactsFilter"]
    """<p>A filter that can be applied to a list of contacts.</p>"""
    page_size: NotRequired["capo_sesv2.types.max_items.MaxItems"]
    """<p>The number of contacts that may be returned at once, which is dependent on if there are more or less contacts than the value of the PageSize. Use this parameter to paginate results. If additional contacts exist beyond the specified limit, the <code>NextToken</code> element is sent in the response. Use the <code>NextToken</code> value in subsequent requests to retrieve additional contacts.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A string token indicating that there might be additional contacts available to be listed. Use the token provided in the Response to use in the subsequent call to ListContacts with the same parameters to retrieve the next page of contacts.</p>"""
    attributes_to_get: NotRequired[
        "capo_sesv2.types.contact_attributes_to_get.ContactAttributesToGet"
    ]
    r"""<p>The names of the contact attributes to return in the <code>AttributesData</code> of each contact. You can specify up to 20 names. You can use this parameter with any filter, or with no filter. If you don't specify this parameter, or if you specify an empty list, <code>ListContacts</code> doesn't return attribute data.</p> <p>To return every attribute in the contact attributes schema of the contact list, specify <code>*</code> as the only name in the list. If the list contains <code>*</code> and any other name, Amazon SES API v2 rejects the request with a <code>BadRequestException</code>.</p> <p>If the contact list has a contact attributes schema, each name other than <code>*</code> must be an attribute in the schema. Otherwise, Amazon SES API v2 rejects the request with a <code>BadRequestException</code>.</p> <p>If the contact list has no schema, each name other than <code>*</code> must still be a valid attribute path, or Amazon SES API v2 rejects the request with a <code>BadRequestException</code>. A period (.) separates nesting levels, so <code>address.city</code> names the <code>city</code> value inside <code>address</code>, never a key that contains a period. A name can have at most 5 levels, and a level can't be empty, contain <code>[</code>, <code>]</code>, or <code>\</code>, or have whitespace at its start or end. Amazon SES API v2 returns the value at each listed path, nested the same way in <code>AttributesData</code>, and <code>*</code> returns every top-level key of each contact. A stored key that itself contains a period can be returned only with <code>*</code>.</p> <p>A request that specifies one or more names also requires permission for <code>ses:GetContact</code> on the contact list, in addition to <code>ses:ListContacts</code>. Without that permission, the request fails with an <code>AccessDeniedException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListContactsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_sesv2.types.list_contacts_filter

        out["Filter"] = capo_sesv2.types.list_contacts_filter.serialize_json(
            value["filter"]
        )
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "attributes_to_get" in value:
        import capo_sesv2.types.contact_attributes_to_get

        out["AttributesToGet"] = (
            capo_sesv2.types.contact_attributes_to_get.serialize_json(
                value["attributes_to_get"]
            )
        )
    return out


def deserialize_json(data: dict) -> ListContactsRequest:
    out: ListContactsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    else:
        out["contact_list_name"] = ""
    if data.get("Filter") is not None:
        import capo_sesv2.types.list_contacts_filter

        out["filter"] = capo_sesv2.types.list_contacts_filter.deserialize_json(
            data["Filter"]
        )
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AttributesToGet") is not None:
        import capo_sesv2.types.contact_attributes_to_get

        out["attributes_to_get"] = (
            capo_sesv2.types.contact_attributes_to_get.deserialize_json(
                data["AttributesToGet"]
            )
        )
    return out


def redact_sensitive(value: ListContactsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filter" in value:
        import capo_sesv2.types.list_contacts_filter

        out["filter"] = capo_sesv2.types.list_contacts_filter.redact_sensitive(
            value["filter"]
        )
    return out
