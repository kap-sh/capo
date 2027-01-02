"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#BrowserEnterprisePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.browser_enterprise_policy_type
    import capo_bedrock_agentcore_control.types.resource_location


class BrowserEnterprisePolicy(TypedDict, closed=True):
    location: "capo_bedrock_agentcore_control.types.resource_location.ResourceLocation"
    """<p>The location of the enterprise policy file.</p>"""
    type: NotRequired[
        "capo_bedrock_agentcore_control.types.browser_enterprise_policy_type.BrowserEnterprisePolicyType"
    ]
    """<p>The type of browser enterprise policy. Available values are <code>MANAGED</code> and <code>RECOMMENDED</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BrowserEnterprisePolicy) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.resource_location

    out["location"] = (
        capo_bedrock_agentcore_control.types.resource_location._serialize_json(
            value["location"]
        )
    )
    if "type" in value:
        import capo_bedrock_agentcore_control.types.browser_enterprise_policy_type

        out["type"] = (
            capo_bedrock_agentcore_control.types.browser_enterprise_policy_type._serialize_json(
                value["type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BrowserEnterprisePolicy:
    out: BrowserEnterprisePolicy = {}  # type: ignore[typeddict-item]
    if data.get("location") is not None:
        import capo_bedrock_agentcore_control.types.resource_location

        out["location"] = (
            capo_bedrock_agentcore_control.types.resource_location._deserialize_json(
                data["location"]
            )
        )
    else:
        out["location"] = {"$unknown": {"name": ""}}
    if data.get("type") is not None:
        import capo_bedrock_agentcore_control.types.browser_enterprise_policy_type

        out["type"] = (
            capo_bedrock_agentcore_control.types.browser_enterprise_policy_type._deserialize_json(
                data["type"]
            )
        )
    return out
