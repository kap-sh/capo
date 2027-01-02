"""Generated from Smithy shape ``com.amazonaws.ec2#AwsOrganizationsFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.aws_organizations_feature

AwsOrganizationsFeatureList: TypeAlias = list[
    "capo_ec2.types.aws_organizations_feature.AwsOrganizationsFeature"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AwsOrganizationsFeatureList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.aws_organizations_feature

        capo_ec2.types.aws_organizations_feature._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
