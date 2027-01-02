"""Generated from Smithy shape ``com.amazonaws.acmpca#ServiceAffiliation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.service_affiliation_code


class ServiceAffiliation(TypedDict, closed=True):
    service_affiliation_code: (
        "capo_acm_pca.types.service_affiliation_code.ServiceAffiliationCode"
    )
    """<p>A code identifying the Amazon Web Services service that the private CA is affiliated with.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceAffiliation) -> dict:
    out: dict = {}
    out["ServiceAffiliationCode"] = value["service_affiliation_code"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ServiceAffiliation:
    out: ServiceAffiliation = {}  # type: ignore[typeddict-item]
    if data.get("ServiceAffiliationCode") is not None:
        out["service_affiliation_code"] = data["ServiceAffiliationCode"]
    else:
        out["service_affiliation_code"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceAffiliation) -> dict:
    out: dict = {}
    out["ServiceAffiliationCode"] = value["service_affiliation_code"]
    return out


def _deserialize_cbor(data: dict) -> ServiceAffiliation:
    out: ServiceAffiliation = {}  # type: ignore[typeddict-item]
    if data.get("ServiceAffiliationCode") is not None:
        out["service_affiliation_code"] = data["ServiceAffiliationCode"]
    else:
        out["service_affiliation_code"] = ""
    return out
