"""Generated from Smithy shape ``com.amazonaws.sesv2#GetContactListResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attributes_schema_details_map
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.description
    import capo_sesv2.types.tag_list
    import capo_sesv2.types.timestamp
    import capo_sesv2.types.topics


class GetContactListResponse(TypedDict, closed=True):
    contact_list_name: NotRequired["capo_sesv2.types.contact_list_name.ContactListName"]
    """<p>The name of the contact list.</p>"""
    topics: NotRequired["capo_sesv2.types.topics.Topics"]
    """<p>An interest group, theme, or label within a list. A contact list can have multiple topics.</p>"""
    description: NotRequired["capo_sesv2.types.description.Description"]
    """<p>A description of what the contact list is about.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>A timestamp noting when the contact list was created.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>A timestamp noting the last time the contact list was updated.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>The tags associated with a contact list.</p>"""
    attributes_schema_details: NotRequired[
        "capo_sesv2.types.contact_attributes_schema_details_map.ContactAttributesSchemaDetailsMap"
    ]
    """<p>The contact attributes schema of the contact list. The map contains the type and the status of each attribute, keyed by attribute name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContactListResponse:
    out: GetContactListResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    if data.get("Topics") is not None:
        import capo_sesv2.types.topics

        out["topics"] = capo_sesv2.types.topics._deserialize_json(data["Topics"])
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    if data.get("Tags") is not None:
        import capo_sesv2.types.tag_list

        out["tags"] = capo_sesv2.types.tag_list._deserialize_json(data["Tags"])
    if data.get("AttributesSchemaDetails") is not None:
        import capo_sesv2.types.contact_attributes_schema_details_map

        out["attributes_schema_details"] = (
            capo_sesv2.types.contact_attributes_schema_details_map._deserialize_json(
                data["AttributesSchemaDetails"]
            )
        )
    return out
