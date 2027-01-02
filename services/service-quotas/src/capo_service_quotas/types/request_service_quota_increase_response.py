"""Generated from Smithy shape ``com.amazonaws.servicequotas#RequestServiceQuotaIncreaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.requested_service_quota_change


class RequestServiceQuotaIncreaseResponse(TypedDict, closed=True):
    requested_quota: NotRequired[
        "capo_service_quotas.types.requested_service_quota_change.RequestedServiceQuotaChange"
    ]
    """<p>Information about the quota increase request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RequestServiceQuotaIncreaseResponse:
    out: RequestServiceQuotaIncreaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestedQuota") is not None:
        import capo_service_quotas.types.requested_service_quota_change

        out["requested_quota"] = (
            capo_service_quotas.types.requested_service_quota_change._deserialize_aws_json_1_1(
                data["RequestedQuota"]
            )
        )
    return out
