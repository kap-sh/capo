"""Generated from Smithy shape ``com.amazonaws.sesv2#ListContactsFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_filter
    import capo_sesv2.types.subscription_status
    import capo_sesv2.types.topic_filter


class ListContactsFilter(TypedDict, closed=True):
    filtered_status: NotRequired[
        "capo_sesv2.types.subscription_status.SubscriptionStatus"
    ]
    """<p>The status by which you are filtering: <code>OPT_IN</code> or <code>OPT_OUT</code>.</p>"""
    topic_filter: NotRequired["capo_sesv2.types.topic_filter.TopicFilter"]
    """<p>Used for filtering by a specific topic preference.</p>"""
    attribute_filter: NotRequired[
        "capo_sesv2.types.contact_attribute_filter.ContactAttributeFilter"
    ]
    """<p>The filter that selects contacts by the values of their contact attributes. You can't use this filter together with <code>FilteredStatus</code> or <code>TopicFilter</code>. If you do, Amazon SES API v2 rejects the request with a <code>BadRequestException</code>.</p> <p>This filter selects contacts by their attribute values, so the contacts that it returns reveal those values. A <code>ListContacts</code> request that contains this filter therefore also requires permission for <code>ses:GetContact</code> on the contact list, in addition to <code>ses:ListContacts</code>. Without that permission, the request fails with an <code>AccessDeniedException</code>.</p> <p>This filter doesn't return attribute data. To return attributes, use <code>AttributesToGet</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListContactsFilter) -> dict:
    out: dict = {}
    if "filtered_status" in value:
        import capo_sesv2.types.subscription_status

        out["FilteredStatus"] = capo_sesv2.types.subscription_status.serialize_json(
            value["filtered_status"]
        )
    if "topic_filter" in value:
        import capo_sesv2.types.topic_filter

        out["TopicFilter"] = capo_sesv2.types.topic_filter.serialize_json(
            value["topic_filter"]
        )
    if "attribute_filter" in value:
        import capo_sesv2.types.contact_attribute_filter

        out["AttributeFilter"] = (
            capo_sesv2.types.contact_attribute_filter.serialize_json(
                value["attribute_filter"]
            )
        )
    return out


def deserialize_json(data: dict) -> ListContactsFilter:
    out: ListContactsFilter = {}  # type: ignore[typeddict-item]
    if data.get("FilteredStatus") is not None:
        import capo_sesv2.types.subscription_status

        out["filtered_status"] = capo_sesv2.types.subscription_status.deserialize_json(
            data["FilteredStatus"]
        )
    if data.get("TopicFilter") is not None:
        import capo_sesv2.types.topic_filter

        out["topic_filter"] = capo_sesv2.types.topic_filter.deserialize_json(
            data["TopicFilter"]
        )
    if data.get("AttributeFilter") is not None:
        import capo_sesv2.types.contact_attribute_filter

        out["attribute_filter"] = (
            capo_sesv2.types.contact_attribute_filter.deserialize_json(
                data["AttributeFilter"]
            )
        )
    return out


def redact_sensitive(value: ListContactsFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attribute_filter" in value:
        import capo_sesv2.types.contact_attribute_filter

        out["attribute_filter"] = (
            capo_sesv2.types.contact_attribute_filter.redact_sensitive(
                value["attribute_filter"]
            )
        )
    return out
