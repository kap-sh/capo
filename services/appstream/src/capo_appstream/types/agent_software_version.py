"""Generated from Smithy shape ``com.amazonaws.appstream#AgentSoftwareVersion``."""

from typing import Literal, TypeAlias

"""<p>The image type is the type of AppStream image resource.</p>"""
AgentSoftwareVersion: TypeAlias = Literal[
    "CURRENT_LATEST",
    "ALWAYS_LATEST",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentSoftwareVersion) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentSoftwareVersion) -> str:
    return value
