"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a project, <code>STANDARD</code> or <code>CLASSIC</code>.</p>"""
ProjectType: TypeAlias = Literal[
    "CLASSIC",
    "STANDARD",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProjectType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ProjectType:
    return cast(ProjectType, data)
