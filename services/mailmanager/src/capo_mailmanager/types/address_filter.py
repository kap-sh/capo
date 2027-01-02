"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddressFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.address_prefix


class AddressFilter(TypedDict, closed=True):
    address_prefix: NotRequired["capo_mailmanager.types.address_prefix.AddressPrefix"]
    """<p>Filter to limit the results to addresses having the provided prefix.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AddressFilter) -> dict:
    out: dict = {}
    if "address_prefix" in value:
        out["AddressPrefix"] = value["address_prefix"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AddressFilter) -> dict:
    out: dict = {}
    if "address_prefix" in value:
        out["AddressPrefix"] = value["address_prefix"]
    return out


def _redact_sensitive(value: AddressFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "address_prefix" in value:
        out["address_prefix"] = "*** Sensitive Data Redacted ***"
    return out
