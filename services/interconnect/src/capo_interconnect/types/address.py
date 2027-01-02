"""Generated from Smithy shape ``com.amazonaws.interconnect#Address``."""

from typing_extensions import NotRequired, TypedDict


class Address(TypedDict, closed=True):
    street: "str"
    """<p>The street name.</p>"""
    address_number: NotRequired["str"]
    """<p>The building or street number.</p>"""
    locality: "str"
    """<p>The city or locality.</p>"""
    region: "str"
    """<p>The state, province or region.</p>"""
    postal_code: "str"
    """<p>The postal code.</p>"""
    country: "str"
    """<p>The ISO 3166 two-letter or three-letter country code.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Address) -> dict:
    out: dict = {}
    out["street"] = value["street"]
    if "address_number" in value:
        out["addressNumber"] = value["address_number"]
    out["locality"] = value["locality"]
    out["region"] = value["region"]
    out["postalCode"] = value["postal_code"]
    out["country"] = value["country"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Address:
    out: Address = {}  # type: ignore[typeddict-item]
    if data.get("street") is not None:
        out["street"] = data["street"]
    else:
        out["street"] = ""
    if data.get("addressNumber") is not None:
        out["address_number"] = data["addressNumber"]
    if data.get("locality") is not None:
        out["locality"] = data["locality"]
    else:
        out["locality"] = ""
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("postalCode") is not None:
        out["postal_code"] = data["postalCode"]
    else:
        out["postal_code"] = ""
    if data.get("country") is not None:
        out["country"] = data["country"]
    else:
        out["country"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Address) -> dict:
    out: dict = {}
    out["street"] = value["street"]
    if "address_number" in value:
        out["addressNumber"] = value["address_number"]
    out["locality"] = value["locality"]
    out["region"] = value["region"]
    out["postalCode"] = value["postal_code"]
    out["country"] = value["country"]
    return out


def _deserialize_cbor(data: dict) -> Address:
    out: Address = {}  # type: ignore[typeddict-item]
    if data.get("street") is not None:
        out["street"] = data["street"]
    else:
        out["street"] = ""
    if data.get("addressNumber") is not None:
        out["address_number"] = data["addressNumber"]
    if data.get("locality") is not None:
        out["locality"] = data["locality"]
    else:
        out["locality"] = ""
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("postalCode") is not None:
        out["postal_code"] = data["postalCode"]
    else:
        out["postal_code"] = ""
    if data.get("country") is not None:
        out["country"] = data["country"]
    else:
        out["country"] = ""
    return out
