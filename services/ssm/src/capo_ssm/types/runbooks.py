"""Generated from Smithy shape ``com.amazonaws.ssm#Runbooks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.runbook

Runbooks: TypeAlias = list["capo_ssm.types.runbook.Runbook"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Runbooks) -> list:
    import capo_ssm.types.runbook

    out: list = []
    for item in value:
        out.append(capo_ssm.types.runbook._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Runbooks:
    import capo_ssm.types.runbook

    out: Runbooks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.runbook._deserialize_aws_json_1_1(item))
    return out
