"""Generated from Smithy shape ``com.amazonaws.billing#BillingViewElement``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_billing.types.account_id
    import capo_billing.types.billing_view_arn
    import capo_billing.types.billing_view_description
    import capo_billing.types.billing_view_health_status
    import capo_billing.types.billing_view_name
    import capo_billing.types.billing_view_type
    import capo_billing.types.expression


class BillingViewElement(TypedDict, closed=True):
    arn: NotRequired["capo_billing.types.billing_view_arn.BillingViewArn"]
    """<p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>"""
    name: NotRequired["capo_billing.types.billing_view_name.BillingViewName"]
    """<p> The account name of the billing view. </p>"""
    description: NotRequired[
        "capo_billing.types.billing_view_description.BillingViewDescription"
    ]
    """<p> The description of the billing view. </p>"""
    billing_view_type: NotRequired[
        "capo_billing.types.billing_view_type.BillingViewType"
    ]
    """<p>The type of billing view. The following values are valid:</p> <ul> <li> <p> <code>PRIMARY</code> - The billing view that contains all cost management data associated with an account.</p> </li> <li> <p> <code>CUSTOM</code> - A billing view that a customer creates from one or more source views.</p> </li> <li> <p> <code>BILLING_GROUP</code> - The billing view for an Billing Conductor billing group.</p> </li> <li> <p> <code>BILLING_TRANSFER</code> - The billing view for the billing data that a bill transfer account is financially responsible for.</p> </li> <li> <p> <code>BILLING_TRANSFER_SHOWBACK</code> - The billing view for billing data configured for showback or chargeback purposes.</p> </li> </ul>"""
    owner_account_id: NotRequired["capo_billing.types.account_id.AccountId"]
    """<p>The account owner of the billing view. </p>"""
    source_account_id: NotRequired["capo_billing.types.account_id.AccountId"]
    """<p> The Amazon Web Services account ID that owns the source billing view, if this is a derived billing view. </p>"""
    data_filter_expression: NotRequired["capo_billing.types.expression.Expression"]
    """<p> See <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html">Expression</a>. Billing view only supports <code>LINKED_ACCOUNT</code>, <code>Tags</code>, and <code>CostCategories</code>. </p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time when the billing view was created. </p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the billing view was last updated. </p>"""
    derived_view_count: NotRequired["int"]
    """<p> The number of billing views that use this billing view as a source. </p>"""
    source_view_count: NotRequired["int"]
    """<p> The number of source views associated with this billing view. </p>"""
    view_definition_last_updated_at: NotRequired["datetime.datetime"]
    """<p> The timestamp of when the billing view definition was last updated. </p>"""
    health_status: NotRequired[
        "capo_billing.types.billing_view_health_status.BillingViewHealthStatus"
    ]
    """<p> The current health status of the billing view. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BillingViewElement:
    out: BillingViewElement = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("billingViewType") is not None:
        import capo_billing.types.billing_view_type

        out["billing_view_type"] = (
            capo_billing.types.billing_view_type._deserialize_aws_json_1_0(
                data["billingViewType"]
            )
        )
    if data.get("ownerAccountId") is not None:
        out["owner_account_id"] = data["ownerAccountId"]
    if data.get("sourceAccountId") is not None:
        out["source_account_id"] = data["sourceAccountId"]
    if data.get("dataFilterExpression") is not None:
        import capo_billing.types.expression

        out["data_filter_expression"] = (
            capo_billing.types.expression._deserialize_aws_json_1_0(
                data["dataFilterExpression"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_billing.types._prelude.timestamp

        out["created_at"] = (
            capo_billing.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_billing.types._prelude.timestamp

        out["updated_at"] = (
            capo_billing.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    if data.get("derivedViewCount") is not None:
        out["derived_view_count"] = data["derivedViewCount"]
    if data.get("sourceViewCount") is not None:
        out["source_view_count"] = data["sourceViewCount"]
    if data.get("viewDefinitionLastUpdatedAt") is not None:
        import capo_billing.types._prelude.timestamp

        out["view_definition_last_updated_at"] = (
            capo_billing.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["viewDefinitionLastUpdatedAt"]
            )
        )
    if data.get("healthStatus") is not None:
        import capo_billing.types.billing_view_health_status

        out["health_status"] = (
            capo_billing.types.billing_view_health_status._deserialize_aws_json_1_0(
                data["healthStatus"]
            )
        )
    return out


def _redact_sensitive(value: BillingViewElement) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
