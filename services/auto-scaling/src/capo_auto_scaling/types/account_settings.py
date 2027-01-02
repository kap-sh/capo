"""Generated from Smithy shape ``com.amazonaws.autoscaling#AccountSettings``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.account_setting

AccountSettings: TypeAlias = list[
    "capo_auto_scaling.types.account_setting.AccountSetting"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AccountSettings:
    import capo_auto_scaling.types.account_setting

    out: AccountSettings = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.account_setting._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AccountSettings:
    import capo_auto_scaling.types.account_setting

    out: AccountSettings = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.account_setting._deserialize_query(child))
    return out
