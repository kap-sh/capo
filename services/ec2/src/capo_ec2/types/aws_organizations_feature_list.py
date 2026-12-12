"""Generated from Smithy shape ``com.amazonaws.ec2#AwsOrganizationsFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.aws_organizations_feature

AwsOrganizationsFeatureList: TypeAlias = list[
    "capo_ec2.types.aws_organizations_feature.AwsOrganizationsFeature"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: AwsOrganizationsFeatureList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.aws_organizations_feature

        capo_ec2.types.aws_organizations_feature.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> AwsOrganizationsFeatureList:
    import capo_ec2.types.aws_organizations_feature

    out: AwsOrganizationsFeatureList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.aws_organizations_feature.deserialize_ec2_query(child)
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> AwsOrganizationsFeatureList:
    import capo_ec2.types.aws_organizations_feature

    out: AwsOrganizationsFeatureList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.aws_organizations_feature.deserialize_ec2_query(child)
        )
    return out
