"""Generated from Smithy shape ``com.amazonaws.amplify#SubDomainSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.sub_domain_setting

SubDomainSettings: TypeAlias = list[
    "capo_amplify.types.sub_domain_setting.SubDomainSetting"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubDomainSettings) -> list:
    import capo_amplify.types.sub_domain_setting

    out: list = []
    for item in value:
        out.append(capo_amplify.types.sub_domain_setting._serialize_json(item))
    return out
