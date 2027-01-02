"""Generated from Smithy shape ``com.amazonaws.emr#StepIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.xml_string_max_len256

StepIdsList: TypeAlias = list["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepIdsList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> StepIdsList:
    return [item for item in data if item is not None]
