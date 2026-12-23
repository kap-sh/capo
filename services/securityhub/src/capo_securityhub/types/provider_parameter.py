"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderParameter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.key_value_pair_key
    import capo_securityhub.types.sensitive_key_value_pair_value


class ProviderParameter(TypedDict, closed=True):
    key: NotRequired["capo_securityhub.types.key_value_pair_key.KeyValuePairKey"]
    """<p>The name of the provider parameter. The capability template declares the parameter names.</p>"""
    value: NotRequired[
        "capo_securityhub.types.sensitive_key_value_pair_value.SensitiveKeyValuePairValue"
    ]
    """<p>The value of the provider parameter.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ProviderParameter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def deserialize_json(data: dict) -> ProviderParameter:
    out: ProviderParameter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out


def redact_sensitive(value: ProviderParameter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
