"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationOptionSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.configuration_option_setting

ConfigurationOptionSettingsList: TypeAlias = list[
    "capo_elastic_beanstalk.types.configuration_option_setting.ConfigurationOptionSetting"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ConfigurationOptionSettingsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.configuration_option_setting

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.configuration_option_setting._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> ConfigurationOptionSettingsList:
    import capo_elastic_beanstalk.types.configuration_option_setting

    out: ConfigurationOptionSettingsList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.configuration_option_setting._deserialize_query(
                child
            )
        )
    return out


def _serialize_query_flat(
    value: ConfigurationOptionSettingsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.configuration_option_setting

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.configuration_option_setting._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ConfigurationOptionSettingsList:
    import capo_elastic_beanstalk.types.configuration_option_setting

    out: ConfigurationOptionSettingsList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.configuration_option_setting._deserialize_query(
                child
            )
        )
    return out
