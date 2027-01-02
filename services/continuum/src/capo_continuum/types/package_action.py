"""Generated from Smithy shape ``com.amazonaws.continuum#PackageAction``."""

from typing import Literal, TypeAlias, cast

"""<p>An action on a package.</p>"""
PackageAction: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PackageAction:
    return cast(PackageAction, data)
