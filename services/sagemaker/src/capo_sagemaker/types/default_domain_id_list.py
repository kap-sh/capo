"""Generated from Smithy shape ``com.amazonaws.sagemaker#DefaultDomainIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.domain_id

DefaultDomainIdList: TypeAlias = list["capo_sagemaker.types.domain_id.DomainId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DefaultDomainIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DefaultDomainIdList:
    return [item for item in data if item is not None]
