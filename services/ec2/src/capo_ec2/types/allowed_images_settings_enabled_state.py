"""Generated from Smithy shape ``com.amazonaws.ec2#AllowedImagesSettingsEnabledState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllowedImagesSettingsEnabledState: TypeAlias = Literal[
    "enabled",
    "audit-mode",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AllowedImagesSettingsEnabledState) -> str:
    return value


def _from_ec2_query_text(text: str) -> AllowedImagesSettingsEnabledState:
    return cast(AllowedImagesSettingsEnabledState, text)


def _serialize_ec2_query(
    value: AllowedImagesSettingsEnabledState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AllowedImagesSettingsEnabledState:
    return _from_ec2_query_text(el.text or "")
