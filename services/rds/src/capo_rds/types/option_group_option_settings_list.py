"""Generated from Smithy shape ``com.amazonaws.rds#OptionGroupOptionSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option_group_option_setting

OptionGroupOptionSettingsList: TypeAlias = list[
    "capo_rds.types.option_group_option_setting.OptionGroupOptionSetting"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OptionGroupOptionSettingsList:
    import capo_rds.types.option_group_option_setting

    out: OptionGroupOptionSettingsList = []
    for child in el.findall("OptionGroupOptionSetting"):
        out.append(capo_rds.types.option_group_option_setting._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> OptionGroupOptionSettingsList:
    import capo_rds.types.option_group_option_setting

    out: OptionGroupOptionSettingsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.option_group_option_setting._deserialize_query(child))
    return out
