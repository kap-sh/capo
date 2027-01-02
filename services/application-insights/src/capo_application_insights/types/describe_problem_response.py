"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DescribeProblemResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.problem
    import capo_application_insights.types.sns_notification_arn


class DescribeProblemResponse(TypedDict, closed=True):
    problem: NotRequired["capo_application_insights.types.problem.Problem"]
    """<p>Information about the problem. </p>"""
    sns_notification_arn: NotRequired[
        "capo_application_insights.types.sns_notification_arn.SNSNotificationArn"
    ]
    """<p> The SNS notification topic ARN of the problem. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProblemResponse:
    out: DescribeProblemResponse = {}  # type: ignore[typeddict-item]
    if data.get("Problem") is not None:
        import capo_application_insights.types.problem

        out["problem"] = (
            capo_application_insights.types.problem._deserialize_aws_json_1_1(
                data["Problem"]
            )
        )
    if data.get("SNSNotificationArn") is not None:
        out["sns_notification_arn"] = data["SNSNotificationArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeProblemResponse:
    out: DescribeProblemResponse = {}  # type: ignore[typeddict-item]
    if data.get("Problem") is not None:
        import capo_application_insights.types.problem

        out["problem"] = capo_application_insights.types.problem._deserialize_cbor(
            data["Problem"]
        )
    if data.get("SNSNotificationArn") is not None:
        out["sns_notification_arn"] = data["SNSNotificationArn"]
    return out
