"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddHeaderAction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.header_name
    import capo_mailmanager.types.header_value


class AddHeaderAction(TypedDict, closed=True):
    header_name: "capo_mailmanager.types.header_name.HeaderName"
    """<p>The name of the header to add to an email. The header must be prefixed with "X-". Headers are added regardless of whether the header name pre-existed in the email.</p>"""
    header_value: "capo_mailmanager.types.header_value.HeaderValue"
    """<p>The value of the header to add to the email.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AddHeaderAction) -> dict:
    out: dict = {}
    out["HeaderName"] = value["header_name"]
    out["HeaderValue"] = value["header_value"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> AddHeaderAction:
    out: AddHeaderAction = {}  # type: ignore[typeddict-item]
    if data.get("HeaderName") is not None:
        out["header_name"] = data["HeaderName"]
    else:
        out["header_name"] = ""
    if data.get("HeaderValue") is not None:
        out["header_value"] = data["HeaderValue"]
    else:
        out["header_value"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AddHeaderAction) -> dict:
    out: dict = {}
    out["HeaderName"] = value["header_name"]
    out["HeaderValue"] = value["header_value"]
    return out


def _deserialize_cbor(data: dict) -> AddHeaderAction:
    out: AddHeaderAction = {}  # type: ignore[typeddict-item]
    if data.get("HeaderName") is not None:
        out["header_name"] = data["HeaderName"]
    else:
        out["header_name"] = ""
    if data.get("HeaderValue") is not None:
        out["header_value"] = data["HeaderValue"]
    else:
        out["header_value"] = ""
    return out
