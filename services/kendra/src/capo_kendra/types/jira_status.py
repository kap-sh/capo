"""Generated from Smithy shape ``com.amazonaws.kendra#JiraStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.string

JiraStatus: TypeAlias = list["capo_kendra.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JiraStatus) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> JiraStatus:
    return [item for item in data if item is not None]
