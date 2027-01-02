"""Generated from Smithy shape ``com.amazonaws.glue#AmazonRedshiftAdvancedOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.amazon_redshift_advanced_option

AmazonRedshiftAdvancedOptions: TypeAlias = list[
    "capo_glue.types.amazon_redshift_advanced_option.AmazonRedshiftAdvancedOption"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AmazonRedshiftAdvancedOptions) -> list:
    import capo_glue.types.amazon_redshift_advanced_option

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.amazon_redshift_advanced_option._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AmazonRedshiftAdvancedOptions:
    import capo_glue.types.amazon_redshift_advanced_option

    out: AmazonRedshiftAdvancedOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.amazon_redshift_advanced_option._deserialize_aws_json_1_1(
                item
            )
        )
    return out
