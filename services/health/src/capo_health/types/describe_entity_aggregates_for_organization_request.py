"""Generated from Smithy shape ``com.amazonaws.health#DescribeEntityAggregatesForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.organization_account_ids_list
    import capo_health.types.organization_entity_aggregate_filter
    import capo_health.types.organization_event_arns_list


class DescribeEntityAggregatesForOrganizationRequest(TypedDict, closed=True):
    event_arns: (
        "capo_health.types.organization_event_arns_list.OrganizationEventArnsList"
    )
    """<p>A list of event ARNs (unique identifiers). For example: <code>"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"</code> </p>"""
    aws_account_ids: NotRequired[
        "capo_health.types.organization_account_ids_list.OrganizationAccountIdsList"
    ]
    """<p>A list of 12-digit Amazon Web Services account numbers that contains the affected entities.</p>"""
    filter: NotRequired[
        "capo_health.types.organization_entity_aggregate_filter.OrganizationEntityAggregateFilter"
    ]
    """<p>Values to narrow the results returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DescribeEntityAggregatesForOrganizationRequest,
) -> dict:
    out: dict = {}
    import capo_health.types.organization_event_arns_list

    out["eventArns"] = (
        capo_health.types.organization_event_arns_list._serialize_aws_json_1_1(
            value["event_arns"]
        )
    )
    if "aws_account_ids" in value:
        import capo_health.types.organization_account_ids_list

        out["awsAccountIds"] = (
            capo_health.types.organization_account_ids_list._serialize_aws_json_1_1(
                value["aws_account_ids"]
            )
        )
    if "filter" in value:
        import capo_health.types.organization_entity_aggregate_filter

        out["filter"] = (
            capo_health.types.organization_entity_aggregate_filter._serialize_aws_json_1_1(
                value["filter"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeEntityAggregatesForOrganizationRequest) -> dict:
    out: dict = {}
    import capo_health.types.organization_event_arns_list

    out["eventArns"] = capo_health.types.organization_event_arns_list._serialize_cbor(
        value["event_arns"]
    )
    if "aws_account_ids" in value:
        import capo_health.types.organization_account_ids_list

        out["awsAccountIds"] = (
            capo_health.types.organization_account_ids_list._serialize_cbor(
                value["aws_account_ids"]
            )
        )
    if "filter" in value:
        import capo_health.types.organization_entity_aggregate_filter

        out["filter"] = (
            capo_health.types.organization_entity_aggregate_filter._serialize_cbor(
                value["filter"]
            )
        )
    return out
