"""Generated from Smithy shape ``com.amazonaws.applicationinsights#LogPatternList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.log_pattern

LogPatternList: TypeAlias = list[
    "capo_application_insights.types.log_pattern.LogPattern"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogPatternList:
    import capo_application_insights.types.log_pattern

    out: LogPatternList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.log_pattern._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LogPatternList:
    import capo_application_insights.types.log_pattern

    out: LogPatternList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_insights.types.log_pattern._deserialize_cbor(item))
    return out
