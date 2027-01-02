"""Generated from Smithy shape ``com.amazonaws.apprunner#DescribeCustomDomainsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn
    import capo_apprunner.types.describe_custom_domains_max_results
    import capo_apprunner.types.string


class DescribeCustomDomainsRequest(TypedDict, closed=True):
    service_arn: "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    """<p>The Amazon Resource Name (ARN) of the App Runner service that you want associated custom domain names to be described for.</p>"""
    next_token: NotRequired["capo_apprunner.types.string.String"]
    """<p>A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.</p> <p>If you don't specify <code>NextToken</code>, the request retrieves the first result page.</p>"""
    max_results: NotRequired[
        "capo_apprunner.types.describe_custom_domains_max_results.DescribeCustomDomainsMaxResults"
    ]
    """<p>The maximum number of results that each response (result page) can include. It's used for a paginated request.</p> <p>If you don't specify <code>MaxResults</code>, the request retrieves all available results in a single response.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeCustomDomainsRequest) -> dict:
    out: dict = {}
    out["ServiceArn"] = value["service_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
