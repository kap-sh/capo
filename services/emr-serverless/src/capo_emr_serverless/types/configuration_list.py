"""Generated from Smithy shape ``com.amazonaws.emrserverless#ConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.configuration

ConfigurationList: TypeAlias = list[
    "capo_emr_serverless.types.configuration.Configuration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationList) -> list:
    import capo_emr_serverless.types.configuration

    out: list = []
    for item in value:
        out.append(capo_emr_serverless.types.configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ConfigurationList:
    import capo_emr_serverless.types.configuration

    out: ConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr_serverless.types.configuration._deserialize_json(item))
    return out


def _redact_sensitive(value: ConfigurationList) -> list[Any]:
    import capo_emr_serverless.types.configuration

    return [
        capo_emr_serverless.types.configuration._redact_sensitive(item)
        for item in value
    ]
