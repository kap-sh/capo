"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsPartition``."""

from typing import Literal, TypeAlias, cast

"""<p>The AWS partition where the opportunity will run. A partition is a group of AWS Regions with its own endpoints and IAM configuration. The only value is <code>aws-eusc</code>, which stands for the AWS European Sovereign Cloud.</p>"""
AwsPartition: TypeAlias = Literal["aws-eusc",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AwsPartition) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AwsPartition:
    return cast(AwsPartition, data)
