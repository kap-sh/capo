"""Generated from Smithy shape ``com.amazonaws.ec2#AwsOrganizationsFeatureStateValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AwsOrganizationsFeatureStateValue: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AwsOrganizationsFeatureStateValue:
    return cast(AwsOrganizationsFeatureStateValue, text)


def _deserialize_ec2_query(el: Element) -> AwsOrganizationsFeatureStateValue:
    return _from_ec2_query_text(el.text or "")
