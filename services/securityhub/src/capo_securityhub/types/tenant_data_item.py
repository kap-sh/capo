"""Generated from Smithy shape ``com.amazonaws.securityhub#TenantDataItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.key_value_pair_key
    import capo_securityhub.types.sensitive_key_value_pair_value


class TenantDataItem(TypedDict, closed=True):
    key: NotRequired["capo_securityhub.types.key_value_pair_key.KeyValuePairKey"]
    """<p>The key of the tenant data item. The product sets the keys that it requires. For the keys that each product requires, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys">Tenant data and deployment parameters</a> in the <i>Security Hub User Guide</i>.</p>"""
    value: NotRequired[
        "capo_securityhub.types.sensitive_key_value_pair_value.SensitiveKeyValuePairValue"
    ]
    """<p>The value of the tenant data item. The product can set a format for the value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TenantDataItem) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> TenantDataItem:
    out: TenantDataItem = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out


def _redact_sensitive(value: TenantDataItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
