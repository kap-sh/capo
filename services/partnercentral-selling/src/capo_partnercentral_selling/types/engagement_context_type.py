"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementContextType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an engagement context. Valid values are <code>CustomerProject</code>, <code>Lead</code>, <code>ProspectingResult</code>, and <code>CustomerAccount</code>.</p>"""
EngagementContextType: TypeAlias = Literal[
    "CustomerProject",
    "Lead",
    "ProspectingResult",
    "CustomerAccount",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementContextType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> EngagementContextType:
    return cast(EngagementContextType, data)
