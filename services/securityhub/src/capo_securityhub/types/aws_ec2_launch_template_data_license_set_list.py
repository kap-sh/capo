"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataLicenseSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_launch_template_data_license_set_details

AwsEc2LaunchTemplateDataLicenseSetList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_launch_template_data_license_set_details.AwsEc2LaunchTemplateDataLicenseSetDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2LaunchTemplateDataLicenseSetList) -> list:
    import capo_securityhub.types.aws_ec2_launch_template_data_license_set_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_license_set_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEc2LaunchTemplateDataLicenseSetList:
    import capo_securityhub.types.aws_ec2_launch_template_data_license_set_details

    out: AwsEc2LaunchTemplateDataLicenseSetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_license_set_details._deserialize_json(
                item
            )
        )
    return out
