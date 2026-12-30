"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The verification status of a target domain.</p>"""
TargetDomainStatus: TypeAlias = Literal[
    "PENDING",
    "VERIFIED",
    "FAILED",
    "UNREACHABLE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> TargetDomainStatus:
    return cast(TargetDomainStatus, data)
