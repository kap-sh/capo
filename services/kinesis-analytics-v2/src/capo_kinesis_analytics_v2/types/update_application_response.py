"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#UpdateApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_kinesis_analytics_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_detail
    import capo_kinesis_analytics_v2.types.operation_id


class UpdateApplicationResponse(TypedDict, closed=True):
    application_detail: (
        "capo_kinesis_analytics_v2.types.application_detail.ApplicationDetail"
    )
    """<p>Describes application updates.</p>"""
    operation_id: NotRequired[
        "capo_kinesis_analytics_v2.types.operation_id.OperationId"
    ]
    """<p>The operation ID that can be used to track the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateApplicationResponse:
    out: UpdateApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationDetail") is not None:
        import capo_kinesis_analytics_v2.types.application_detail

        out["application_detail"] = (
            capo_kinesis_analytics_v2.types.application_detail._deserialize_aws_json_1_1(
                data["ApplicationDetail"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateApplicationResponse.application_detail required"
        )
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out
