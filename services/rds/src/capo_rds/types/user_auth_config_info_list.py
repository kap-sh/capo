"""Generated from Smithy shape ``com.amazonaws.rds#UserAuthConfigInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.user_auth_config_info

UserAuthConfigInfoList: TypeAlias = list[
    "capo_rds.types.user_auth_config_info.UserAuthConfigInfo"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UserAuthConfigInfoList:
    import capo_rds.types.user_auth_config_info

    out: UserAuthConfigInfoList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.user_auth_config_info._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> UserAuthConfigInfoList:
    import capo_rds.types.user_auth_config_info

    out: UserAuthConfigInfoList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.user_auth_config_info._deserialize_query(child))
    return out
