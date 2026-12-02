"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#OnBehalfOfIdentity``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether scheduled runs of a workflow carry identity context in addition to the execution role.</p>"""
OnBehalfOfIdentity: TypeAlias = Literal[
    "EXECUTION_ROLE",
    "ORIGIN_IDENTITY",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OnBehalfOfIdentity) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> OnBehalfOfIdentity:
    return cast(OnBehalfOfIdentity, data)
