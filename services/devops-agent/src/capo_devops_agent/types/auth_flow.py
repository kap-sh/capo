"""Generated from Smithy shape ``com.amazonaws.devopsagent#AuthFlow``."""

from typing import Literal, TypeAlias

"""<p>Authentication flow type for operator app.</p>"""
AuthFlow: TypeAlias = Literal[
    "iam",
    "idc",
    "idp",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthFlow) -> str:
    return value
