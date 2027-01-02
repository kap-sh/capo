"""Generated from Smithy shape ``com.amazonaws.acm#GeneralNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.general_name

GeneralNameList: TypeAlias = list["capo_acm.types.general_name.GeneralName"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GeneralNameList:
    import capo_acm.types.general_name

    out: GeneralNameList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.general_name._deserialize_aws_json_1_1(item))
    return out
