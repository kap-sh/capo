"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticBeanstalkEnvironmentOptionSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting

AwsElasticBeanstalkEnvironmentOptionSettings: TypeAlias = list[
    "capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting.AwsElasticBeanstalkEnvironmentOptionSetting"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticBeanstalkEnvironmentOptionSettings) -> list:
    import capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsElasticBeanstalkEnvironmentOptionSettings:
    import capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting

    out: AwsElasticBeanstalkEnvironmentOptionSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_elastic_beanstalk_environment_option_setting._deserialize_json(
                item
            )
        )
    return out
