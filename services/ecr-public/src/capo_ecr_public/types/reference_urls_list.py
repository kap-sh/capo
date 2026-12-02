"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ReferenceUrlsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.url

ReferenceUrlsList: TypeAlias = list["capo_ecr_public.types.url.Url"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ReferenceUrlsList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> ReferenceUrlsList:
    return [item for item in data if item is not None]
