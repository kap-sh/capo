"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListRecoveryPointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.recovery_point_list


class ListRecoveryPointsResponse(TypedDict, closed=True):
    recovery_points: NotRequired[
        "capo_redshift_serverless.types.recovery_point_list.RecoveryPointList"
    ]
    """<p>The returned recovery point objects.</p>"""
    next_token: NotRequired["str"]
    """<p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRecoveryPointsResponse:
    out: ListRecoveryPointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("recoveryPoints") is not None:
        import capo_redshift_serverless.types.recovery_point_list

        out["recovery_points"] = (
            capo_redshift_serverless.types.recovery_point_list._deserialize_aws_json_1_1(
                data["recoveryPoints"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
