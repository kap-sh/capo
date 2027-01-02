"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PatternTokens``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.pattern_token

PatternTokens: TypeAlias = list["capo_cloudwatch_logs.types.pattern_token.PatternToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PatternTokens:
    import capo_cloudwatch_logs.types.pattern_token

    out: PatternTokens = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.pattern_token._deserialize_aws_json_1_1(item)
        )
    return out
