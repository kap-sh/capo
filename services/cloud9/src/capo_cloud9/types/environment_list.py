"""Generated from Smithy shape ``com.amazonaws.cloud9#EnvironmentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloud9.types.environment

EnvironmentList: TypeAlias = list["capo_cloud9.types.environment.Environment"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EnvironmentList:
    import capo_cloud9.types.environment

    out: EnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloud9.types.environment._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: EnvironmentList) -> list[Any]:
    import capo_cloud9.types.environment

    return [capo_cloud9.types.environment._redact_sensitive(item) for item in value]
