"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribePoolsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.pool_information_list


class DescribePoolsResult(TypedDict, closed=True):
    pools: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.pool_information_list.PoolInformationList"
    ]
    """<p>An array of PoolInformation objects that contain the details for the requested pools. </p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribePoolsResult:
    out: DescribePoolsResult = {}  # type: ignore[typeddict-item]
    if data.get("Pools") is not None:
        import capo_pinpoint_sms_voice_v2.types.pool_information_list

        out["pools"] = (
            capo_pinpoint_sms_voice_v2.types.pool_information_list._deserialize_aws_json_1_0(
                data["Pools"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
