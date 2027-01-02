"""Generated from Smithy shape ``com.amazonaws.workspacesweb#IpRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.ip_rule

IpRuleList: TypeAlias = list["capo_workspaces_web.types.ip_rule.IpRule"]


# --- restJson1 ser/de ---
def _serialize_json(value: IpRuleList) -> list:
    import capo_workspaces_web.types.ip_rule

    out: list = []
    for item in value:
        out.append(capo_workspaces_web.types.ip_rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IpRuleList:
    import capo_workspaces_web.types.ip_rule

    out: IpRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_web.types.ip_rule._deserialize_json(item))
    return out
