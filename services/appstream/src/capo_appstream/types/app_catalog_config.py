"""Generated from Smithy shape ``com.amazonaws.appstream#AppCatalogConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.application_config

AppCatalogConfig: TypeAlias = list[
    "capo_appstream.types.application_config.ApplicationConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AppCatalogConfig) -> list:
    import capo_appstream.types.application_config

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.application_config._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AppCatalogConfig) -> list:
    import capo_appstream.types.application_config

    out: list = []
    for item in value:
        out.append(capo_appstream.types.application_config._serialize_cbor(item))
    return out


def _redact_sensitive(value: AppCatalogConfig) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
