"""Generated from Smithy shape ``com.amazonaws.acmpca#Qualifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.string256


class Qualifier(TypedDict, closed=True):
    cps_uri: "capo_acm_pca.types.string256.String256"
    """<p>Contains a pointer to a certification practice statement (CPS) published by the CA.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Qualifier) -> dict:
    out: dict = {}
    out["CpsUri"] = value["cps_uri"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Qualifier) -> dict:
    out: dict = {}
    out["CpsUri"] = value["cps_uri"]
    return out
