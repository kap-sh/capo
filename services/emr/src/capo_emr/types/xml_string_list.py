"""Generated from Smithy shape ``com.amazonaws.emr#XmlStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.xml_string

XmlStringList: TypeAlias = list["capo_emr.types.xml_string.XmlString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: XmlStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> XmlStringList:
    return [item for item in data if item is not None]
