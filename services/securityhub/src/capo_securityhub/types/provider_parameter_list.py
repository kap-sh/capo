"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.provider_parameter

ProviderParameterList: TypeAlias = list[
    "capo_securityhub.types.provider_parameter.ProviderParameter"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProviderParameterList) -> list:
    import capo_securityhub.types.provider_parameter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.provider_parameter.serialize_json(item))
    return out


def deserialize_json(data: list) -> ProviderParameterList:
    import capo_securityhub.types.provider_parameter

    out: ProviderParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.provider_parameter.deserialize_json(item))
    return out


def redact_sensitive(value: ProviderParameterList) -> list[Any]:
    import capo_securityhub.types.provider_parameter

    return [
        capo_securityhub.types.provider_parameter.redact_sensitive(item)
        for item in value
    ]
