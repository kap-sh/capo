"""Generated from Smithy shape ``com.amazonaws.servicequotas#QuotaUtilizationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.applied_value
    import capo_service_quotas.types.default_value
    import capo_service_quotas.types.quota_adjustable
    import capo_service_quotas.types.quota_code
    import capo_service_quotas.types.quota_metric_namespace
    import capo_service_quotas.types.quota_name
    import capo_service_quotas.types.service_code
    import capo_service_quotas.types.service_name
    import capo_service_quotas.types.utilization_pct


class QuotaUtilizationInfo(TypedDict, closed=True):
    quota_code: NotRequired["capo_service_quotas.types.quota_code.QuotaCode"]
    """<p>The quota identifier.</p>"""
    service_code: NotRequired["capo_service_quotas.types.service_code.ServiceCode"]
    """<p>The service identifier.</p>"""
    quota_name: NotRequired["capo_service_quotas.types.quota_name.QuotaName"]
    """<p>The quota name.</p>"""
    namespace: NotRequired[
        "capo_service_quotas.types.quota_metric_namespace.QuotaMetricNamespace"
    ]
    """<p>The namespace of the metric used to track quota usage.</p>"""
    utilization: NotRequired["capo_service_quotas.types.utilization_pct.UtilizationPct"]
    """<p>The utilization percentage of the quota, calculated as (current usage / applied value) × 100. Values range from 0.0 to 100.0 or higher if usage exceeds the quota limit.</p>"""
    default_value: NotRequired["capo_service_quotas.types.default_value.DefaultValue"]
    """<p>The default value of the quota.</p>"""
    applied_value: NotRequired["capo_service_quotas.types.applied_value.AppliedValue"]
    """<p>The applied value of the quota, which may be higher than the default value if a quota increase has been requested and approved.</p>"""
    service_name: NotRequired["capo_service_quotas.types.service_name.ServiceName"]
    """<p>The service name.</p>"""
    adjustable: "capo_service_quotas.types.quota_adjustable.QuotaAdjustable"
    """<p>Indicates whether the quota value can be increased.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QuotaUtilizationInfo:
    out: QuotaUtilizationInfo = {}  # type: ignore[typeddict-item]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("QuotaName") is not None:
        out["quota_name"] = data["QuotaName"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Utilization") is not None:
        out["utilization"] = float(data["Utilization"])
    if data.get("DefaultValue") is not None:
        out["default_value"] = float(data["DefaultValue"])
    if data.get("AppliedValue") is not None:
        out["applied_value"] = float(data["AppliedValue"])
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("Adjustable") is not None:
        out["adjustable"] = data["Adjustable"]
    else:
        out["adjustable"] = False
    return out
