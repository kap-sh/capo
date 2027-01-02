"""Generated from Smithy shape ``com.amazonaws.servicequotas#ListServicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.next_token
    import capo_service_quotas.types.service_info_list_definition


class ListServicesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_service_quotas.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""
    services: NotRequired[
        "capo_service_quotas.types.service_info_list_definition.ServiceInfoListDefinition"
    ]
    """<p>The list of the Amazon Web Services service names and service codes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListServicesResponse:
    out: ListServicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Services") is not None:
        import capo_service_quotas.types.service_info_list_definition

        out["services"] = (
            capo_service_quotas.types.service_info_list_definition._deserialize_aws_json_1_1(
                data["Services"]
            )
        )
    return out
