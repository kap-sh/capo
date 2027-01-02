"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DescribeAlarmContributorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_contributors
    import capo_cloudwatch.types.next_token


class DescribeAlarmContributorsOutput(TypedDict, closed=True):
    alarm_contributors: NotRequired[
        "capo_cloudwatch.types.alarm_contributors.AlarmContributors"
    ]
    """<p>A list of alarm contributors that provide details about the individual time series contributing to the alarm's state.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token that marks the start of the next batch of returned results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeAlarmContributorsOutput:
    out: DescribeAlarmContributorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlarmContributors") is not None:
        import capo_cloudwatch.types.alarm_contributors

        out["alarm_contributors"] = (
            capo_cloudwatch.types.alarm_contributors._deserialize_aws_json_1_0(
                data["AlarmContributors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAlarmContributorsOutput:
    out: DescribeAlarmContributorsOutput = {}  # type: ignore[typeddict-item]
    child_alarm_contributors = el.find("AlarmContributors")
    if child_alarm_contributors is not None:
        import capo_cloudwatch.types.alarm_contributors

        out["alarm_contributors"] = (
            capo_cloudwatch.types.alarm_contributors._deserialize_query(
                child_alarm_contributors
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeAlarmContributorsOutput:
    out: DescribeAlarmContributorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlarmContributors") is not None:
        import capo_cloudwatch.types.alarm_contributors

        out["alarm_contributors"] = (
            capo_cloudwatch.types.alarm_contributors._deserialize_cbor(
                data["AlarmContributors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
