"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateErrorCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LaunchTemplateErrorCode: TypeAlias = Literal[
    "launchTemplateIdDoesNotExist",
    "launchTemplateIdMalformed",
    "launchTemplateNameDoesNotExist",
    "launchTemplateNameMalformed",
    "launchTemplateVersionDoesNotExist",
    "unexpectedError",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> LaunchTemplateErrorCode:
    return cast(LaunchTemplateErrorCode, text)


def _deserialize_ec2_query(el: Element) -> LaunchTemplateErrorCode:
    return _from_ec2_query_text(el.text or "")
