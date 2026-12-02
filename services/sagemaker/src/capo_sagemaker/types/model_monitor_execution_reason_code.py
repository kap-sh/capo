"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorExecutionReasonCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason that an execution produced no scored result.</p>"""
ModelMonitorExecutionReasonCode: TypeAlias = Literal[
    "NoTraffic",
    "MostlyUnparsable",
    "SpansMissingTraceId",
    "NoUsableSpans",
    "TracesIncomplete",
    "SamplingExcludedAll",
    "AllUnevaluable",
    "TraceFormatNotSupported",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorExecutionReasonCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ModelMonitorExecutionReasonCode:
    return cast(ModelMonitorExecutionReasonCode, data)
