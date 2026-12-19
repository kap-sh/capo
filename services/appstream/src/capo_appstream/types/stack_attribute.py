"""Generated from Smithy shape ``com.amazonaws.appstream#StackAttribute``."""

from typing import Literal, TypeAlias, cast

"""<p>The stack attributes to delete.</p> <ul> <li> <p>STORAGE_CONNECTORS</p> </li> <li> <p>STORAGE_CONNECTOR_HOMEFOLDERS</p> </li> <li> <p>STORAGE_CONNECTOR_GOOGLE_DRIVE</p> </li> <li> <p>STORAGE_CONNECTOR_ONE_DRIVE</p> </li> <li> <p>REDIRECT_URL</p> </li> <li> <p>FEEDBACK_URL</p> </li> <li> <p>THEME_NAME</p> </li> <li> <p>USER_SETTINGS</p> </li> <li> <p>EMBED_HOST_DOMAINS</p> </li> <li> <p>IAM_ROLE_ARN</p> </li> <li> <p>ACCESS_ENDPOINTS</p> </li> <li> <p>STREAMING_EXPERIENCE_SETTINGS</p> </li> <li> <p>AGENT_ACCESS_CONFIG</p> </li> <li> <p>AGENT_ACCESS_CONFIG_KMS_KEY_ARN</p> </li> <li> <p>STORAGE_CONNECTOR_AUTHENTICATION</p> </li> <li> <p>WEB_AUTHN_REDIRECTION</p> </li> <li> <p>NETWORK_OPTIMIZER_CONFIGURATION</p> </li> </ul>"""
StackAttribute: TypeAlias = Literal[
    "STORAGE_CONNECTORS",
    "STORAGE_CONNECTOR_HOMEFOLDERS",
    "STORAGE_CONNECTOR_GOOGLE_DRIVE",
    "STORAGE_CONNECTOR_ONE_DRIVE",
    "REDIRECT_URL",
    "FEEDBACK_URL",
    "THEME_NAME",
    "USER_SETTINGS",
    "EMBED_HOST_DOMAINS",
    "IAM_ROLE_ARN",
    "ACCESS_ENDPOINTS",
    "STREAMING_EXPERIENCE_SETTINGS",
    "CONTENT_REDIRECTION",
    "WEB_AUTHN_REDIRECTION",
    "AGENT_ACCESS_CONFIG",
    "AGENT_ACCESS_CONFIG_KMS_KEY_ARN",
    "STORAGE_CONNECTOR_AUTHENTICATION",
    "NETWORK_OPTIMIZER_CONFIGURATION",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StackAttribute) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> StackAttribute:
    return cast(StackAttribute, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StackAttribute) -> str:
    return value


def deserialize_cbor(data: str) -> StackAttribute:
    return cast(StackAttribute, data)
