"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeComplianceByResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_by_resources
    import capo_config_service.types.next_token


class DescribeComplianceByResourceResponse(TypedDict, closed=True):
    compliance_by_resources: NotRequired[
        "capo_config_service.types.compliance_by_resources.ComplianceByResources"
    ]
    """<p>Indicates whether the specified Amazon Web Services resource complies with all of the Config rules that evaluate it.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeComplianceByResourceResponse:
    out: DescribeComplianceByResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceByResources") is not None:
        import capo_config_service.types.compliance_by_resources

        out["compliance_by_resources"] = (
            capo_config_service.types.compliance_by_resources._deserialize_aws_json_1_1(
                data["ComplianceByResources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
