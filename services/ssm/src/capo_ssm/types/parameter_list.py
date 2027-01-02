"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter

ParameterList: TypeAlias = list["capo_ssm.types.parameter.Parameter"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterList:
    import capo_ssm.types.parameter

    out: ParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.parameter._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: ParameterList) -> list[Any]:
    import capo_ssm.types.parameter

    return [capo_ssm.types.parameter._redact_sensitive(item) for item in value]
