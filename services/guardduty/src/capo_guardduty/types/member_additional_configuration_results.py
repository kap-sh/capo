"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberAdditionalConfigurationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.member_additional_configuration_result

MemberAdditionalConfigurationResults: TypeAlias = list[
    "capo_guardduty.types.member_additional_configuration_result.MemberAdditionalConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberAdditionalConfigurationResults:
    import capo_guardduty.types.member_additional_configuration_result

    out: MemberAdditionalConfigurationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.member_additional_configuration_result._deserialize_json(
                item
            )
        )
    return out
