"""Generated from Smithy shape ``com.amazonaws.workspaces#DeletableSamlProperty``."""

from typing import Literal, TypeAlias

DeletableSamlProperty: TypeAlias = Literal[
    "SAML_PROPERTIES_USER_ACCESS_URL",
    "SAML_PROPERTIES_RELAY_STATE_PARAMETER_NAME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletableSamlProperty) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletableSamlProperty) -> str:
    return value
