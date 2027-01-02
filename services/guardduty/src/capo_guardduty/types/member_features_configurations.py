"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberFeaturesConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.member_features_configuration

MemberFeaturesConfigurations: TypeAlias = list[
    "capo_guardduty.types.member_features_configuration.MemberFeaturesConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemberFeaturesConfigurations) -> list:
    import capo_guardduty.types.member_features_configuration

    out: list = []
    for item in value:
        out.append(
            capo_guardduty.types.member_features_configuration._serialize_json(item)
        )
    return out
