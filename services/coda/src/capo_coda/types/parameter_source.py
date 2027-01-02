"""Generated from Smithy shape ``com.amazonaws.coda#ParameterSource``."""

from typing import Literal, TypeAlias, cast

"""<p>The source of a parameter's value.</p>"""
ParameterSource: TypeAlias = Literal["SERVICE_PROVIDER",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParameterSource) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ParameterSource:
    return cast(ParameterSource, data)
