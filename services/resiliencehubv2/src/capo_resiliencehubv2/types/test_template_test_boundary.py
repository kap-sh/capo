"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateTestBoundary``."""

from typing import Literal, TypeAlias, cast

"""<p>The scope of the disruption that a test template simulates. The value is one of the following:</p> <ul> <li> <p>AVAILABILITY_ZONE — the actions affect a single Availability Zone. Every action must be able to target a single Availability Zone.</p> </li> <li> <p>REGION — the actions affect a single AWS Region.</p> </li> <li> <p>MULTI_REGION — the actions affect more than one AWS Region.</p> </li> </ul>"""
TestTemplateTestBoundary: TypeAlias = Literal[
    "MULTI_REGION",
    "AVAILABILITY_ZONE",
    "REGION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestTemplateTestBoundary) -> str:
    return value


def _deserialize_json(data: str) -> TestTemplateTestBoundary:
    return cast(TestTemplateTestBoundary, data)
