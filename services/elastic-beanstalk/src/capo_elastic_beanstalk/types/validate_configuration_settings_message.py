"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ValidateConfigurationSettingsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.configuration_option_settings_list
    import capo_elastic_beanstalk.types.configuration_template_name
    import capo_elastic_beanstalk.types.environment_name


class ValidateConfigurationSettingsMessage(TypedDict, closed=True):
    application_name: "capo_elastic_beanstalk.types.application_name.ApplicationName"
    """<p>The name of the application that the configuration template or environment belongs to.</p>"""
    template_name: NotRequired[
        "capo_elastic_beanstalk.types.configuration_template_name.ConfigurationTemplateName"
    ]
    """<p>The name of the configuration template to validate the settings against.</p> <p>Condition: You cannot specify both this and an environment name.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the environment to validate the settings against.</p> <p>Condition: You cannot specify both this and a configuration template name.</p>"""
    option_settings: "capo_elastic_beanstalk.types.configuration_option_settings_list.ConfigurationOptionSettingsList"
    """<p>A list of the options and desired values to evaluate.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ValidateConfigurationSettingsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    if "template_name" in value:
        pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    import capo_elastic_beanstalk.types.configuration_option_settings_list

    capo_elastic_beanstalk.types.configuration_option_settings_list._serialize_query(
        value["option_settings"], pairs, f"{key_prefix}OptionSettings"
    )
