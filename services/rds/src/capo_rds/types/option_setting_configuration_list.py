"""Generated from Smithy shape ``com.amazonaws.rds#OptionSettingConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option_setting

OptionSettingConfigurationList: TypeAlias = list[
    "capo_rds.types.option_setting.OptionSetting"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OptionSettingConfigurationList:
    import capo_rds.types.option_setting

    out: OptionSettingConfigurationList = []
    for child in el.findall("OptionSetting"):
        out.append(capo_rds.types.option_setting._deserialize_query(child))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> OptionSettingConfigurationList:
    import capo_rds.types.option_setting

    out: OptionSettingConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.option_setting._deserialize_query(child))
    return out


def _redact_sensitive(value: OptionSettingConfigurationList) -> list[Any]:
    import capo_rds.types.option_setting

    return [capo_rds.types.option_setting._redact_sensitive(item) for item in value]
