"""Generated from Smithy shape ``com.amazonaws.dsql#VersionAction``."""

from typing import Literal, TypeAlias, cast

"""<p>The action for a major version of a cluster. The following actions are available:</p> <dl> <dt>DEFAULT</dt> <dd> <p>The version accepts connections and is the default for new connections.</p> </dd> <dt>ALLOW</dt> <dd> <p>The version accepts connections that request it, but isn't the default.</p> </dd> <dt>DRAIN</dt> <dd> <p>The version stops accepting new connections and ends existing connections.</p> </dd> <dt>CANCEL</dt> <dd> <p>Aurora DSQL removes the version because the upgrade to it was canceled.</p> </dd> <dt>DECOMMISSION</dt> <dd> <p>Aurora DSQL retires the version permanently.</p> </dd> </dl>"""
VersionAction: TypeAlias = Literal[
    "DEFAULT",
    "ALLOW",
    "DRAIN",
    "CANCEL",
    "DECOMMISSION",
]


# --- restJson1 ser/de ---
def serialize_json(value: VersionAction) -> str:
    return value


def deserialize_json(data: str) -> VersionAction:
    return cast(VersionAction, data)
