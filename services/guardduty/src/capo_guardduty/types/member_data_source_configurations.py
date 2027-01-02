"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberDataSourceConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.member_data_source_configuration

MemberDataSourceConfigurations: TypeAlias = list[
    "capo_guardduty.types.member_data_source_configuration.MemberDataSourceConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberDataSourceConfigurations:
    import capo_guardduty.types.member_data_source_configuration

    out: MemberDataSourceConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.member_data_source_configuration._deserialize_json(
                item
            )
        )
    return out
