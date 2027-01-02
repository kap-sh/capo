"""Generated from Smithy shape ``com.amazonaws.servicequotas#PutServiceQuotaIncreaseRequestIntoTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.service_quota_increase_request_in_template


class PutServiceQuotaIncreaseRequestIntoTemplateResponse(TypedDict, closed=True):
    service_quota_increase_request_in_template: NotRequired[
        "capo_service_quotas.types.service_quota_increase_request_in_template.ServiceQuotaIncreaseRequestInTemplate"
    ]
    """<p>Information about the quota increase request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> PutServiceQuotaIncreaseRequestIntoTemplateResponse:
    out: PutServiceQuotaIncreaseRequestIntoTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServiceQuotaIncreaseRequestInTemplate") is not None:
        import capo_service_quotas.types.service_quota_increase_request_in_template

        out["service_quota_increase_request_in_template"] = (
            capo_service_quotas.types.service_quota_increase_request_in_template._deserialize_aws_json_1_1(
                data["ServiceQuotaIncreaseRequestInTemplate"]
            )
        )
    return out
