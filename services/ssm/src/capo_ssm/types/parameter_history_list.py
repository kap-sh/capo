"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterHistoryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter_history

ParameterHistoryList: TypeAlias = list[
    "capo_ssm.types.parameter_history.ParameterHistory"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterHistoryList:
    import capo_ssm.types.parameter_history

    out: ParameterHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.parameter_history._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: ParameterHistoryList) -> list[Any]:
    import capo_ssm.types.parameter_history

    return [capo_ssm.types.parameter_history._redact_sensitive(item) for item in value]
