"""Generated from Smithy shape ``com.amazonaws.servicequotas#ListAWSDefaultServiceQuotasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.next_token
    import capo_service_quotas.types.service_quota_list_definition


class ListAWSDefaultServiceQuotasResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_service_quotas.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""
    quotas: NotRequired[
        "capo_service_quotas.types.service_quota_list_definition.ServiceQuotaListDefinition"
    ]
    """<p>Information about the quotas.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAWSDefaultServiceQuotasResponse:
    out: ListAWSDefaultServiceQuotasResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Quotas") is not None:
        import capo_service_quotas.types.service_quota_list_definition

        out["quotas"] = (
            capo_service_quotas.types.service_quota_list_definition._deserialize_aws_json_1_1(
                data["Quotas"]
            )
        )
    return out
