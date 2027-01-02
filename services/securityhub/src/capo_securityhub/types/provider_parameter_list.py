"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.provider_parameter

ProviderParameterList: TypeAlias = list[
    "capo_securityhub.types.provider_parameter.ProviderParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderParameterList) -> list:
    import capo_securityhub.types.provider_parameter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.provider_parameter._serialize_json(item))
    return out


def _redact_sensitive(value: ProviderParameterList) -> list[Any]:
    import capo_securityhub.types.provider_parameter

    return [
        capo_securityhub.types.provider_parameter._redact_sensitive(item)
        for item in value
    ]
