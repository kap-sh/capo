"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVerifiedAccessInstanceLoggingConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.next_token
    import capo_ec2.types.verified_access_instance_logging_configuration_list


class DescribeVerifiedAccessInstanceLoggingConfigurationsResult(TypedDict, closed=True):
    logging_configurations: NotRequired[
        "capo_ec2.types.verified_access_instance_logging_configuration_list.VerifiedAccessInstanceLoggingConfigurationList"
    ]
    """<p>The logging configuration for the Verified Access instances.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeVerifiedAccessInstanceLoggingConfigurationsResult:
    out: DescribeVerifiedAccessInstanceLoggingConfigurationsResult = {}  # type: ignore[typeddict-item]
    child_logging_configurations = el.find("loggingConfigurationSet")
    if child_logging_configurations is not None:
        import capo_ec2.types.verified_access_instance_logging_configuration_list

        out["logging_configurations"] = (
            capo_ec2.types.verified_access_instance_logging_configuration_list._deserialize_ec2_query(
                child_logging_configurations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
