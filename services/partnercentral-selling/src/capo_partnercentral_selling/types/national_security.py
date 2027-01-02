"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#NationalSecurity``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether the opportunity involves national security. The value is <code>Yes</code> if it does, or <code>No</code> if it doesn't.</p>"""
NationalSecurity: TypeAlias = Literal[
    "Yes",
    "No",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NationalSecurity) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> NationalSecurity:
    return cast(NationalSecurity, data)
