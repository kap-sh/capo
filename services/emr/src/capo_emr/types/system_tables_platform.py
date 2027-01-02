"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesPlatform``."""

from typing import Literal, TypeAlias, cast

"""<p>An Amazon EMR platform that system tables can be enabled for: <code>EMR_EC2</code> (Amazon EMR on EC2), <code>EMR_SERVERLESS</code> (Amazon EMR Serverless), or <code>EMR_EKS</code> (Amazon EMR on EKS).</p>"""
SystemTablesPlatform: TypeAlias = Literal[
    "EMR_EC2",
    "EMR_SERVERLESS",
    "EMR_EKS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTablesPlatform) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SystemTablesPlatform:
    return cast(SystemTablesPlatform, data)
