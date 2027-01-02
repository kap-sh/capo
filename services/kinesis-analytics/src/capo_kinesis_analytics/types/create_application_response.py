"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#CreateApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis_analytics.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_summary


class CreateApplicationResponse(TypedDict, closed=True):
    application_summary: (
        "capo_kinesis_analytics.types.application_summary.ApplicationSummary"
    )
    """<p>In response to your <code>CreateApplication</code> request, Amazon Kinesis Analytics returns a response with a summary of the application it created, including the application Amazon Resource Name (ARN), name, and status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateApplicationResponse:
    out: CreateApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationSummary") is not None:
        import capo_kinesis_analytics.types.application_summary

        out["application_summary"] = (
            capo_kinesis_analytics.types.application_summary._deserialize_aws_json_1_1(
                data["ApplicationSummary"]
            )
        )
    else:
        raise DeserializationError(
            "CreateApplicationResponse.application_summary required"
        )
    return out
