"""Generated from Smithy shape ``com.amazonaws.emr#XmlStringMaxLen256List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.xml_string_max_len256

XmlStringMaxLen256List: TypeAlias = list[
    "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: XmlStringMaxLen256List) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> XmlStringMaxLen256List:
    return [item for item in data if item is not None]
