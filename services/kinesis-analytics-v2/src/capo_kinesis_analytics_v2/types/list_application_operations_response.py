"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ListApplicationOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_operation_info_list
    import capo_kinesis_analytics_v2.types.next_token


class ListApplicationOperationsResponse(TypedDict, closed=True):
    application_operation_info_list: NotRequired[
        "capo_kinesis_analytics_v2.types.application_operation_info_list.ApplicationOperationInfoList"
    ]
    next_token: NotRequired["capo_kinesis_analytics_v2.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApplicationOperationsResponse:
    out: ListApplicationOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationOperationInfoList") is not None:
        import capo_kinesis_analytics_v2.types.application_operation_info_list

        out["application_operation_info_list"] = (
            capo_kinesis_analytics_v2.types.application_operation_info_list._deserialize_aws_json_1_1(
                data["ApplicationOperationInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
