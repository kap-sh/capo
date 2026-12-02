"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListOrganizationEnrollmentConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organization_target_type


class ListOrganizationEnrollmentConfigurationsRequest(TypedDict, closed=True):
    target_type: NotRequired[
        "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType"
    ]
    """<p> The target type to use to filter the results. If you specify <code>OrganizationalUnit</code>, the results also include configurations stored on the organization root. If you don't specify a target type, the operation returns configurations for every target type. </p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of organization enrollment configurations to return in a single response. If you don't specify a value, the default is 1,000. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p> The token to use to retrieve the next page of results. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: ListOrganizationEnrollmentConfigurationsRequest,
) -> dict:
    out: dict = {}
    if "target_type" in value:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["targetType"] = (
            capo_compute_optimizer_automation.types.organization_target_type.serialize_aws_json_1_0(
                value["target_type"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> ListOrganizationEnrollmentConfigurationsRequest:
    out: ListOrganizationEnrollmentConfigurationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetType") is not None:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["target_type"] = (
            capo_compute_optimizer_automation.types.organization_target_type.deserialize_aws_json_1_0(
                data["targetType"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListOrganizationEnrollmentConfigurationsRequest) -> dict:
    out: dict = {}
    if "target_type" in value:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["targetType"] = (
            capo_compute_optimizer_automation.types.organization_target_type.serialize_cbor(
                value["target_type"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListOrganizationEnrollmentConfigurationsRequest:
    out: ListOrganizationEnrollmentConfigurationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetType") is not None:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["target_type"] = (
            capo_compute_optimizer_automation.types.organization_target_type.deserialize_cbor(
                data["targetType"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
