"""Generated from Smithy shape ``com.amazon.awshealthlakedatatransformationfrontendservice#TransformDataWarningList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_healthlake.types.transform_data_warning

TransformDataWarningList: TypeAlias = list[
    "capo_healthlake.types.transform_data_warning.TransformDataWarning"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: TransformDataWarningList) -> list:
    import capo_healthlake.types.transform_data_warning

    out: list = []
    for item in value:
        out.append(
            capo_healthlake.types.transform_data_warning.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> TransformDataWarningList:
    import capo_healthlake.types.transform_data_warning

    out: TransformDataWarningList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_healthlake.types.transform_data_warning.deserialize_aws_json_1_0(item)
        )
    return out
