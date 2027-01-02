"""Generated from Smithy shape ``com.amazonaws.docdb#EventSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.boolean
    import capo_docdb.types.event_categories_list
    import capo_docdb.types.source_ids_list
    import capo_docdb.types.string


class EventSubscription(TypedDict, closed=True):
    customer_aws_id: NotRequired["capo_docdb.types.string.String"]
    """<p>The Amazon Web Services customer account that is associated with the Amazon DocumentDB event notification subscription.</p>"""
    cust_subscription_id: NotRequired["capo_docdb.types.string.String"]
    """<p>The Amazon DocumentDB event notification subscription ID.</p>"""
    sns_topic_arn: NotRequired["capo_docdb.types.string.String"]
    """<p>The topic ARN of the Amazon DocumentDB event notification subscription.</p>"""
    status: NotRequired["capo_docdb.types.string.String"]
    """<p>The status of the Amazon DocumentDB event notification subscription.</p> <p>Constraints:</p> <p>Can be one of the following: <code>creating</code>, <code>modifying</code>, <code>deleting</code>, <code>active</code>, <code>no-permission</code>, <code>topic-not-exist</code> </p> <p>The <code>no-permission</code> status indicates that Amazon DocumentDB no longer has permission to post to the SNS topic. The <code>topic-not-exist</code> status indicates that the topic was deleted after the subscription was created.</p>"""
    subscription_creation_time: NotRequired["capo_docdb.types.string.String"]
    """<p>The time at which the Amazon DocumentDB event notification subscription was created.</p>"""
    source_type: NotRequired["capo_docdb.types.string.String"]
    """<p>The source type for the Amazon DocumentDB event notification subscription.</p>"""
    source_ids_list: NotRequired["capo_docdb.types.source_ids_list.SourceIdsList"]
    """<p>A list of source IDs for the Amazon DocumentDB event notification subscription.</p>"""
    event_categories_list: NotRequired[
        "capo_docdb.types.event_categories_list.EventCategoriesList"
    ]
    """<p>A list of event categories for the Amazon DocumentDB event notification subscription.</p>"""
    enabled: NotRequired["capo_docdb.types.boolean.Boolean"]
    """<p>A Boolean value indicating whether the subscription is enabled. A value of <code>true</code> indicates that the subscription is enabled.</p>"""
    event_subscription_arn: NotRequired["capo_docdb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the event subscription.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventSubscription:
    out: EventSubscription = {}  # type: ignore[typeddict-item]
    child_customer_aws_id = el.find("CustomerAwsId")
    if child_customer_aws_id is not None:
        out["customer_aws_id"] = str(child_customer_aws_id.text or "")
    child_cust_subscription_id = el.find("CustSubscriptionId")
    if child_cust_subscription_id is not None:
        out["cust_subscription_id"] = str(child_cust_subscription_id.text or "")
    child_sns_topic_arn = el.find("SnsTopicArn")
    if child_sns_topic_arn is not None:
        out["sns_topic_arn"] = str(child_sns_topic_arn.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    child_subscription_creation_time = el.find("SubscriptionCreationTime")
    if child_subscription_creation_time is not None:
        out["subscription_creation_time"] = str(
            child_subscription_creation_time.text or ""
        )
    child_source_type = el.find("SourceType")
    if child_source_type is not None:
        out["source_type"] = str(child_source_type.text or "")
    child_source_ids_list = el.find("SourceIdsList")
    if child_source_ids_list is not None:
        import capo_docdb.types.source_ids_list

        out["source_ids_list"] = capo_docdb.types.source_ids_list._deserialize_query(
            child_source_ids_list
        )
    child_event_categories_list = el.find("EventCategoriesList")
    if child_event_categories_list is not None:
        import capo_docdb.types.event_categories_list

        out["event_categories_list"] = (
            capo_docdb.types.event_categories_list._deserialize_query(
                child_event_categories_list
            )
        )
    child_enabled = el.find("Enabled")
    if child_enabled is not None:
        out["enabled"] = (child_enabled.text or "").lower() == "true"
    child_event_subscription_arn = el.find("EventSubscriptionArn")
    if child_event_subscription_arn is not None:
        out["event_subscription_arn"] = str(child_event_subscription_arn.text or "")
    return out
