"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a resource. The only valid value is <code>Opportunity</code>.</p>"""
ResourceType: TypeAlias = Literal["Opportunity",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ResourceType:
    return cast(ResourceType, data)
