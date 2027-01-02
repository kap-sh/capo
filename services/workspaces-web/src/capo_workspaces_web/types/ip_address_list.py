"""Generated from Smithy shape ``com.amazonaws.workspacesweb#IpAddressList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.ip_address

IpAddressList: TypeAlias = list["capo_workspaces_web.types.ip_address.IpAddress"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpAddressList:
    return [item for item in data if item is not None]


def _redact_sensitive(value: IpAddressList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
