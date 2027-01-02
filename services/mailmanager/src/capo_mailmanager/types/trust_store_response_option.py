"""Generated from Smithy shape ``com.amazonaws.mailmanager#TrustStoreResponseOption``."""

from typing import Literal, TypeAlias

"""<p>Specifies whether to include trust store contents in the GetIngressPoint response.</p>"""
TrustStoreResponseOption: TypeAlias = Literal[
    "EXCLUDE",
    "INCLUDE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TrustStoreResponseOption) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TrustStoreResponseOption) -> str:
    return value
