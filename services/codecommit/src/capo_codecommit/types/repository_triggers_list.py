"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryTriggersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_trigger

RepositoryTriggersList: TypeAlias = list[
    "capo_codecommit.types.repository_trigger.RepositoryTrigger"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryTriggersList) -> list:
    import capo_codecommit.types.repository_trigger

    out: list = []
    for item in value:
        out.append(
            capo_codecommit.types.repository_trigger._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RepositoryTriggersList:
    import capo_codecommit.types.repository_trigger

    out: RepositoryTriggersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.repository_trigger._deserialize_aws_json_1_1(item)
        )
    return out
