"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeRemediationExceptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.remediation_exceptions
    import capo_config_service.types.string


class DescribeRemediationExceptionsResponse(TypedDict, closed=True):
    remediation_exceptions: NotRequired[
        "capo_config_service.types.remediation_exceptions.RemediationExceptions"
    ]
    """<p>Returns a list of remediation exception objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned in a previous request that you use to request the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRemediationExceptionsResponse:
    out: DescribeRemediationExceptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RemediationExceptions") is not None:
        import capo_config_service.types.remediation_exceptions

        out["remediation_exceptions"] = (
            capo_config_service.types.remediation_exceptions._deserialize_aws_json_1_1(
                data["RemediationExceptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
