"""Generated from Smithy shape ``com.amazonaws.servicequotas#ServiceQuota``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.applied_level_enum
    import capo_service_quotas.types.error_reason
    import capo_service_quotas.types.global_quota
    import capo_service_quotas.types.metric_info
    import capo_service_quotas.types.quota_adjustable
    import capo_service_quotas.types.quota_arn
    import capo_service_quotas.types.quota_code
    import capo_service_quotas.types.quota_context_info
    import capo_service_quotas.types.quota_description
    import capo_service_quotas.types.quota_name
    import capo_service_quotas.types.quota_period
    import capo_service_quotas.types.quota_unit
    import capo_service_quotas.types.quota_value
    import capo_service_quotas.types.service_code
    import capo_service_quotas.types.service_name


class ServiceQuota(TypedDict, closed=True):
    service_code: NotRequired["capo_service_quotas.types.service_code.ServiceCode"]
    """<p>Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the <a>ListServices</a> operation.</p>"""
    service_name: NotRequired["capo_service_quotas.types.service_name.ServiceName"]
    """<p>Specifies the service name.</p>"""
    quota_arn: NotRequired["capo_service_quotas.types.quota_arn.QuotaArn"]
    """<p>The Amazon Resource Name (ARN) of the quota.</p>"""
    quota_code: NotRequired["capo_service_quotas.types.quota_code.QuotaCode"]
    """<p>Specifies the quota identifier. To find the quota code for a specific quota, use the <a>ListServiceQuotas</a> operation, and look for the <code>QuotaCode</code> response in the output for the quota you want.</p>"""
    quota_name: NotRequired["capo_service_quotas.types.quota_name.QuotaName"]
    """<p>Specifies the quota name.</p>"""
    value: NotRequired["capo_service_quotas.types.quota_value.QuotaValue"]
    """<p>The quota value.</p>"""
    unit: NotRequired["capo_service_quotas.types.quota_unit.QuotaUnit"]
    """<p>The unit of measurement.</p>"""
    adjustable: "capo_service_quotas.types.quota_adjustable.QuotaAdjustable"
    """<p>Indicates whether the quota value can be increased.</p>"""
    global_quota: "capo_service_quotas.types.global_quota.GlobalQuota"
    """<p>Indicates whether the quota is global.</p>"""
    usage_metric: NotRequired["capo_service_quotas.types.metric_info.MetricInfo"]
    """<p>Information about the measurement.</p>"""
    period: NotRequired["capo_service_quotas.types.quota_period.QuotaPeriod"]
    """<p>The period of time.</p>"""
    error_reason: NotRequired["capo_service_quotas.types.error_reason.ErrorReason"]
    """<p>The error code and error reason.</p>"""
    quota_applied_at_level: NotRequired[
        "capo_service_quotas.types.applied_level_enum.AppliedLevelEnum"
    ]
    """<p>Filters the response to return applied quota values for the <code>ACCOUNT</code>, <code>RESOURCE</code>, or <code>ALL</code> levels. <code>ACCOUNT</code> is the default.</p>"""
    quota_context: NotRequired[
        "capo_service_quotas.types.quota_context_info.QuotaContextInfo"
    ]
    """<p>The context for this service quota.</p>"""
    description: NotRequired[
        "capo_service_quotas.types.quota_description.QuotaDescription"
    ]
    """<p>The quota description. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceQuota:
    out: ServiceQuota = {}  # type: ignore[typeddict-item]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("QuotaArn") is not None:
        out["quota_arn"] = data["QuotaArn"]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    if data.get("QuotaName") is not None:
        out["quota_name"] = data["QuotaName"]
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    if data.get("Adjustable") is not None:
        out["adjustable"] = data["Adjustable"]
    else:
        out["adjustable"] = False
    if data.get("GlobalQuota") is not None:
        out["global_quota"] = data["GlobalQuota"]
    else:
        out["global_quota"] = False
    if data.get("UsageMetric") is not None:
        import capo_service_quotas.types.metric_info

        out["usage_metric"] = (
            capo_service_quotas.types.metric_info._deserialize_aws_json_1_1(
                data["UsageMetric"]
            )
        )
    if data.get("Period") is not None:
        import capo_service_quotas.types.quota_period

        out["period"] = (
            capo_service_quotas.types.quota_period._deserialize_aws_json_1_1(
                data["Period"]
            )
        )
    if data.get("ErrorReason") is not None:
        import capo_service_quotas.types.error_reason

        out["error_reason"] = (
            capo_service_quotas.types.error_reason._deserialize_aws_json_1_1(
                data["ErrorReason"]
            )
        )
    if data.get("QuotaAppliedAtLevel") is not None:
        import capo_service_quotas.types.applied_level_enum

        out["quota_applied_at_level"] = (
            capo_service_quotas.types.applied_level_enum._deserialize_aws_json_1_1(
                data["QuotaAppliedAtLevel"]
            )
        )
    if data.get("QuotaContext") is not None:
        import capo_service_quotas.types.quota_context_info

        out["quota_context"] = (
            capo_service_quotas.types.quota_context_info._deserialize_aws_json_1_1(
                data["QuotaContext"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
