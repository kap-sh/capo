"""Generated from Smithy shape ``com.amazonaws.coda#ParameterValueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.parameter_value

ParameterValueList: TypeAlias = list["capo_coda.types.parameter_value.ParameterValue"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParameterValueList) -> list:
    import capo_coda.types.parameter_value

    out: list = []
    for item in value:
        out.append(capo_coda.types.parameter_value._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> ParameterValueList:
    import capo_coda.types.parameter_value

    out: ParameterValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.parameter_value._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: ParameterValueList) -> list[Any]:
    import capo_coda.types.parameter_value

    return [capo_coda.types.parameter_value._redact_sensitive(item) for item in value]
