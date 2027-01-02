"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeRetentionConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.next_token
    import capo_config_service.types.retention_configuration_list


class DescribeRetentionConfigurationsResponse(TypedDict, closed=True):
    retention_configurations: NotRequired[
        "capo_config_service.types.retention_configuration_list.RetentionConfigurationList"
    ]
    """<p>Returns a retention configuration object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRetentionConfigurationsResponse:
    out: DescribeRetentionConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RetentionConfigurations") is not None:
        import capo_config_service.types.retention_configuration_list

        out["retention_configurations"] = (
            capo_config_service.types.retention_configuration_list._deserialize_aws_json_1_1(
                data["RetentionConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
