"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestBoundary``."""

from typing import Literal, TypeAlias, cast

"""<p>The scope of the disruption that a test simulates. Same values as <code>TestTemplateTestBoundary</code>.</p>"""
TestBoundary: TypeAlias = Literal[
    "MULTI_REGION",
    "AVAILABILITY_ZONE",
    "REGION",
]


# --- restJson1 ser/de ---
def serialize_json(value: TestBoundary) -> str:
    return value


def deserialize_json(data: str) -> TestBoundary:
    return cast(TestBoundary, data)
