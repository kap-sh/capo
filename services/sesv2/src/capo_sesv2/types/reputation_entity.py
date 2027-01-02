"""Generated from Smithy shape ``com.amazonaws.sesv2#ReputationEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name
    import capo_sesv2.types.recommendation_impact
    import capo_sesv2.types.reputation_entity_reference
    import capo_sesv2.types.reputation_entity_type
    import capo_sesv2.types.sending_status
    import capo_sesv2.types.status_record


class ReputationEntity(TypedDict, closed=True):
    reputation_entity_reference: NotRequired[
        "capo_sesv2.types.reputation_entity_reference.ReputationEntityReference"
    ]
    """<p>The unique identifier for the reputation entity. For resource-type entities, this is the Amazon Resource Name (ARN) of the resource.</p>"""
    reputation_entity_type: NotRequired[
        "capo_sesv2.types.reputation_entity_type.ReputationEntityType"
    ]
    """<p>The type of reputation entity. Currently, only <code>RESOURCE</code> type entities are supported.</p>"""
    reputation_management_policy: NotRequired[
        "capo_sesv2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the reputation management policy applied to this entity. This is an Amazon Web Services Amazon SES-managed policy.</p>"""
    customer_managed_status: NotRequired["capo_sesv2.types.status_record.StatusRecord"]
    """<p>The customer-managed status record for this reputation entity, including the current status, cause description, and last updated timestamp.</p>"""
    aws_ses_managed_status: NotRequired["capo_sesv2.types.status_record.StatusRecord"]
    """<p>The Amazon Web Services Amazon SES-managed status record for this reputation entity, including the current status, cause description, and last updated timestamp.</p>"""
    sending_status_aggregate: NotRequired[
        "capo_sesv2.types.sending_status.SendingStatus"
    ]
    """<p>The aggregate sending status that determines whether the entity is allowed to send emails. This status is derived from both the customer-managed and Amazon Web Services Amazon SES-managed statuses. If either the customer-managed status or the Amazon Web Services Amazon SES-managed status is <code>DISABLED</code>, the aggregate status will be <code>DISABLED</code> and the entity will not be allowed to send emails. When the customer-managed status is set to <code>REINSTATED</code>, the entity can continue sending even if there are active reputation findings, provided the Amazon Web Services Amazon SES-managed status also permits sending. The entity can only send emails when both statuses permit sending.</p>"""
    reputation_impact: NotRequired[
        "capo_sesv2.types.recommendation_impact.RecommendationImpact"
    ]
    """<p>The reputation impact level for this entity, representing the highest impact reputation finding currently active. Reputation findings can be retrieved using the <code>ListRecommendations</code> operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReputationEntity:
    out: ReputationEntity = {}  # type: ignore[typeddict-item]
    if data.get("ReputationEntityReference") is not None:
        out["reputation_entity_reference"] = data["ReputationEntityReference"]
    if data.get("ReputationEntityType") is not None:
        import capo_sesv2.types.reputation_entity_type

        out["reputation_entity_type"] = (
            capo_sesv2.types.reputation_entity_type._deserialize_json(
                data["ReputationEntityType"]
            )
        )
    if data.get("ReputationManagementPolicy") is not None:
        out["reputation_management_policy"] = data["ReputationManagementPolicy"]
    if data.get("CustomerManagedStatus") is not None:
        import capo_sesv2.types.status_record

        out["customer_managed_status"] = (
            capo_sesv2.types.status_record._deserialize_json(
                data["CustomerManagedStatus"]
            )
        )
    if data.get("AwsSesManagedStatus") is not None:
        import capo_sesv2.types.status_record

        out["aws_ses_managed_status"] = (
            capo_sesv2.types.status_record._deserialize_json(
                data["AwsSesManagedStatus"]
            )
        )
    if data.get("SendingStatusAggregate") is not None:
        import capo_sesv2.types.sending_status

        out["sending_status_aggregate"] = (
            capo_sesv2.types.sending_status._deserialize_json(
                data["SendingStatusAggregate"]
            )
        )
    if data.get("ReputationImpact") is not None:
        import capo_sesv2.types.recommendation_impact

        out["reputation_impact"] = (
            capo_sesv2.types.recommendation_impact._deserialize_json(
                data["ReputationImpact"]
            )
        )
    return out
