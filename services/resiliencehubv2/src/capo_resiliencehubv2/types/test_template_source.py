"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateSource``."""

from typing import Literal, TypeAlias, cast

"""<p>Where a test template comes from, relative to you. The value is one of the following:</p> <ul> <li> <p>AWS — a recommended test template owned by AWS.</p> </li> <li> <p>SELF — a custom test template in your account, including one that you share with your organization.</p> </li> <li> <p>CROSS_ACCOUNT — a custom test template that another account in your organization shares with you.</p> </li> </ul>"""
TestTemplateSource: TypeAlias = Literal[
    "AWS",
    "SELF",
    "CROSS_ACCOUNT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestTemplateSource) -> str:
    return value


def _deserialize_json(data: str) -> TestTemplateSource:
    return cast(TestTemplateSource, data)
