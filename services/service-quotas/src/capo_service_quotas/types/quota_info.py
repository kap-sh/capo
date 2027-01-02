"""Generated from Smithy shape ``com.amazonaws.servicequotas#QuotaInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.quota_code
    import capo_service_quotas.types.quota_name


class QuotaInfo(TypedDict, closed=True):
    quota_code: NotRequired["capo_service_quotas.types.quota_code.QuotaCode"]
    """<p>The Service Quotas code for the Amazon Web Services service monitored with Automatic Management.</p>"""
    quota_name: NotRequired["capo_service_quotas.types.quota_name.QuotaName"]
    """<p>The Service Quotas name for the Amazon Web Services service monitored with Automatic Management.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QuotaInfo:
    out: QuotaInfo = {}  # type: ignore[typeddict-item]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    if data.get("QuotaName") is not None:
        out["quota_name"] = data["QuotaName"]
    return out
