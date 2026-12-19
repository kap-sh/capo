"""Generated from Smithy shape ``com.amazonaws.securityhub#EnableSecurityHubV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.security_hub_plan
    import capo_securityhub.types.tag_map


class EnableSecurityHubV2Request(TypedDict, closed=True):
    tags: NotRequired["capo_securityhub.types.tag_map.TagMap"]
    """<p>The tags to add to the hub V2 resource when you enable Security Hub.</p>"""
    security_hub_plan: NotRequired[
        "capo_securityhub.types.security_hub_plan.SecurityHubPlan"
    ]
    """<p>The Security Hub plan to enable for the account in the current Amazon Web Services Region. Valid values are the following:</p> <ul> <li> <p> <code>SECURITYHUB</code> - The standard Security Hub plan.</p> </li> <li> <p> <code>SECURITYHUB_ESSENTIALS</code> - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (<code>NETWORK_SCANNING</code>), that aren't available with the <code>SECURITYHUB</code> plan.</p> </li> </ul> <p>If you omit this parameter, the default is <code>SECURITYHUB_ESSENTIALS</code>.</p> <p>If Security Hub is already enabled with a different plan, the request fails with a <code>ConflictException</code>. To change the plan of an enabled account, use <code>UpdateSecurityHubV2</code>. If an organization policy sets a plan for the account in the current Amazon Web Services Region, the plan that you specify must match it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnableSecurityHubV2Request) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_securityhub.types.tag_map

        out["Tags"] = capo_securityhub.types.tag_map.serialize_json(value["tags"])
    if "security_hub_plan" in value:
        import capo_securityhub.types.security_hub_plan

        out["SecurityHubPlan"] = (
            capo_securityhub.types.security_hub_plan.serialize_json(
                value["security_hub_plan"]
            )
        )
    return out


def deserialize_json(data: dict) -> EnableSecurityHubV2Request:
    out: EnableSecurityHubV2Request = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_securityhub.types.tag_map

        out["tags"] = capo_securityhub.types.tag_map.deserialize_json(data["Tags"])
    if data.get("SecurityHubPlan") is not None:
        import capo_securityhub.types.security_hub_plan

        out["security_hub_plan"] = (
            capo_securityhub.types.security_hub_plan.deserialize_json(
                data["SecurityHubPlan"]
            )
        )
    return out
