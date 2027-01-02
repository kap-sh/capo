"""Generated from Smithy shape ``com.amazonaws.ec2#MacSystemIntegrityProtectionSettingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MacSystemIntegrityProtectionSettingStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: MacSystemIntegrityProtectionSettingStatus) -> str:
    return value


def _from_ec2_query_text(text: str) -> MacSystemIntegrityProtectionSettingStatus:
    return cast(MacSystemIntegrityProtectionSettingStatus, text)


def _serialize_ec2_query(
    value: MacSystemIntegrityProtectionSettingStatus,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> MacSystemIntegrityProtectionSettingStatus:
    return _from_ec2_query_text(el.text or "")
