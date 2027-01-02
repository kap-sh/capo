"""Generated from Smithy shape ``com.amazonaws.securityhub#DeploymentParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.key_value_pair_key
    import capo_securityhub.types.key_value_pair_value


class DeploymentParameter(TypedDict, closed=True):
    key: NotRequired["capo_securityhub.types.key_value_pair_key.KeyValuePairKey"]
    """<p>The name of the parameter. The capability template declares the parameter names. For the parameters of each capability, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys">Tenant data and deployment parameters</a> in the <i>Security Hub User Guide</i>.</p>"""
    value: NotRequired["capo_securityhub.types.key_value_pair_value.KeyValuePairValue"]
    """<p>The value of the parameter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentParameter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> DeploymentParameter:
    out: DeploymentParameter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
