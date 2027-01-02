"""Generated from Smithy shape ``com.amazonaws.emr#LogTypesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_list

LogTypesMap: TypeAlias = dict[
    "capo_emr.types.xml_string.XmlString",
    "capo_emr.types.xml_string_list.XmlStringList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LogTypesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_emr.types.xml_string_list

        out[key] = capo_emr.types.xml_string_list._serialize_aws_json_1_1(value)
    return out


def _deserialize_aws_json_1_1(data: dict) -> LogTypesMap:
    out: LogTypesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_emr.types.xml_string_list

        out[key] = capo_emr.types.xml_string_list._deserialize_aws_json_1_1(value)
    return out
