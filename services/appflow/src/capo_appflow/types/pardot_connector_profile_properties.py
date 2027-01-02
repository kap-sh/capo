"""Generated from Smithy shape ``com.amazonaws.appflow#PardotConnectorProfileProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.boolean
    import capo_appflow.types.business_unit_id
    import capo_appflow.types.instance_url


class PardotConnectorProfileProperties(TypedDict, closed=True):
    instance_url: NotRequired["capo_appflow.types.instance_url.InstanceUrl"]
    """<p>The location of the Salesforce Pardot resource.</p>"""
    is_sandbox_environment: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether the connector profile applies to a sandbox or production environment.</p>"""
    business_unit_id: NotRequired["capo_appflow.types.business_unit_id.BusinessUnitId"]
    """<p>The business unit id of Salesforce Pardot instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PardotConnectorProfileProperties) -> dict:
    out: dict = {}
    if "instance_url" in value:
        out["instanceUrl"] = value["instance_url"]
    out["isSandboxEnvironment"] = value.get("is_sandbox_environment", False)
    if "business_unit_id" in value:
        out["businessUnitId"] = value["business_unit_id"]
    return out


def _deserialize_json(data: dict) -> PardotConnectorProfileProperties:
    out: PardotConnectorProfileProperties = {}  # type: ignore[typeddict-item]
    if data.get("instanceUrl") is not None:
        out["instance_url"] = data["instanceUrl"]
    if data.get("isSandboxEnvironment") is not None:
        out["is_sandbox_environment"] = data["isSandboxEnvironment"]
    else:
        out["is_sandbox_environment"] = False
    if data.get("businessUnitId") is not None:
        out["business_unit_id"] = data["businessUnitId"]
    return out
