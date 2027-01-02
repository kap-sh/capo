"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UsageLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.usage_limit_breach_action
    import capo_redshift_serverless.types.usage_limit_period
    import capo_redshift_serverless.types.usage_limit_usage_type


class UsageLimit(TypedDict, closed=True):
    usage_limit_id: NotRequired["str"]
    """<p>The identifier of the usage limit.</p>"""
    usage_limit_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the resource associated with the usage limit.</p>"""
    resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) that identifies the Amazon Redshift Serverless resource.</p>"""
    usage_type: NotRequired[
        "capo_redshift_serverless.types.usage_limit_usage_type.UsageLimitUsageType"
    ]
    """<p>The Amazon Redshift Serverless feature to limit.</p>"""
    amount: NotRequired["int"]
    """<p>The limit amount. If time-based, this amount is in RPUs consumed per hour. If data-based, this amount is in terabytes (TB). The value must be a positive number.</p>"""
    period: NotRequired[
        "capo_redshift_serverless.types.usage_limit_period.UsageLimitPeriod"
    ]
    """<p>The time period that the amount applies to. A weekly period begins on Sunday. The default is monthly.</p>"""
    breach_action: NotRequired[
        "capo_redshift_serverless.types.usage_limit_breach_action.UsageLimitBreachAction"
    ]
    """<p>The action that Amazon Redshift Serverless takes when the limit is reached.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UsageLimit:
    out: UsageLimit = {}  # type: ignore[typeddict-item]
    if data.get("usageLimitId") is not None:
        out["usage_limit_id"] = data["usageLimitId"]
    if data.get("usageLimitArn") is not None:
        out["usage_limit_arn"] = data["usageLimitArn"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("amount") is not None:
        out["amount"] = data["amount"]
    if data.get("period") is not None:
        out["period"] = data["period"]
    if data.get("breachAction") is not None:
        out["breach_action"] = data["breachAction"]
    return out
