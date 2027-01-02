"""Generated from Smithy shape ``com.amazonaws.dsql#VersionAction``."""

from typing import Literal, TypeAlias, cast

"""<p>The action for a major version of a cluster.</p> <p> <code>CANCEL</code> appears only in responses. You can't specify it in an <i>UpdateCluster</i> request. To cancel an upgrade, omit the new version from <code>versions</code>.</p>"""
VersionAction: TypeAlias = Literal[
    "DEFAULT",
    "ALLOW",
    "DRAIN",
    "CANCEL",
    "DECOMMISSION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VersionAction) -> str:
    return value


def _deserialize_json(data: str) -> VersionAction:
    return cast(VersionAction, data)
