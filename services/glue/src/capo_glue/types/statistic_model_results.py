"""Generated from Smithy shape ``com.amazonaws.glue#StatisticModelResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.statistic_model_result

StatisticModelResults: TypeAlias = list[
    "capo_glue.types.statistic_model_result.StatisticModelResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatisticModelResults:
    import capo_glue.types.statistic_model_result

    out: StatisticModelResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.statistic_model_result._deserialize_aws_json_1_1(item)
        )
    return out
