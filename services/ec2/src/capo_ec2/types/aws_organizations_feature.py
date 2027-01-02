"""Generated from Smithy shape ``com.amazonaws.ec2#AwsOrganizationsFeature``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AwsOrganizationsFeature: TypeAlias = Literal["image-organization-path-stamping",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AwsOrganizationsFeature) -> str:
    return value


def _from_ec2_query_text(text: str) -> AwsOrganizationsFeature:
    return cast(AwsOrganizationsFeature, text)


def _serialize_ec2_query(
    value: AwsOrganizationsFeature, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AwsOrganizationsFeature:
    return _from_ec2_query_text(el.text or "")
