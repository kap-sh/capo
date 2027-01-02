"""Generated from Smithy shape ``com.amazonaws.sagemaker#PartnerAppAdminUserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.non_empty_string256

PartnerAppAdminUserList: TypeAlias = list[
    "capo_sagemaker.types.non_empty_string256.NonEmptyString256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartnerAppAdminUserList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PartnerAppAdminUserList:
    return [item for item in data if item is not None]
