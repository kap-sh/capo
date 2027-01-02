"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#CreatePlatformVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.configuration_option_settings_list
    import capo_elastic_beanstalk.types.environment_name
    import capo_elastic_beanstalk.types.platform_name
    import capo_elastic_beanstalk.types.platform_version
    import capo_elastic_beanstalk.types.s3_location
    import capo_elastic_beanstalk.types.tags


class CreatePlatformVersionRequest(TypedDict, closed=True):
    platform_name: "capo_elastic_beanstalk.types.platform_name.PlatformName"
    """<p>The name of your custom platform.</p>"""
    platform_version: "capo_elastic_beanstalk.types.platform_version.PlatformVersion"
    """<p>The number, such as 1.0.2, for the new platform version.</p>"""
    platform_definition_bundle: "capo_elastic_beanstalk.types.s3_location.S3Location"
    """<p>The location of the platform definition archive in Amazon S3.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the builder environment.</p>"""
    option_settings: NotRequired[
        "capo_elastic_beanstalk.types.configuration_option_settings_list.ConfigurationOptionSettingsList"
    ]
    """<p>The configuration option settings to apply to the builder environment.</p>"""
    tags: NotRequired["capo_elastic_beanstalk.types.tags.Tags"]
    """<p>Specifies the tags applied to the new platform version.</p> <p>Elastic Beanstalk applies these tags only to the platform version. Environments that you create using the platform version don't inherit the tags.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreatePlatformVersionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}PlatformName", str(value["platform_name"])))
    pairs.append((f"{key_prefix}PlatformVersion", str(value["platform_version"])))
    import capo_elastic_beanstalk.types.s3_location

    capo_elastic_beanstalk.types.s3_location._serialize_query(
        value["platform_definition_bundle"],
        pairs,
        f"{key_prefix}PlatformDefinitionBundle",
    )
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "option_settings" in value:
        import capo_elastic_beanstalk.types.configuration_option_settings_list

        capo_elastic_beanstalk.types.configuration_option_settings_list._serialize_query(
            value["option_settings"], pairs, f"{key_prefix}OptionSettings"
        )
    if "tags" in value:
        import capo_elastic_beanstalk.types.tags

        capo_elastic_beanstalk.types.tags._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
