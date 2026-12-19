"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateSecurityHubV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.security_hub_plan


class UpdateSecurityHubV2Request(TypedDict, closed=True):
    security_hub_plan: NotRequired[
        "capo_securityhub.types.security_hub_plan.SecurityHubPlan"
    ]
    """<p>The Security Hub plan to use for the account in the current Amazon Web Services Region. Valid values are the following:</p> <ul> <li> <p> <code>SECURITYHUB</code> - The standard Security Hub plan.</p> </li> <li> <p> <code>SECURITYHUB_ESSENTIALS</code> - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (<code>NETWORK_SCANNING</code>), that aren't available with the <code>SECURITYHUB</code> plan.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSecurityHubV2Request) -> dict:
    out: dict = {}
    if "security_hub_plan" in value:
        import capo_securityhub.types.security_hub_plan

        out["SecurityHubPlan"] = (
            capo_securityhub.types.security_hub_plan.serialize_json(
                value["security_hub_plan"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateSecurityHubV2Request:
    out: UpdateSecurityHubV2Request = {}  # type: ignore[typeddict-item]
    if data.get("SecurityHubPlan") is not None:
        import capo_securityhub.types.security_hub_plan

        out["security_hub_plan"] = (
            capo_securityhub.types.security_hub_plan.deserialize_json(
                data["SecurityHubPlan"]
            )
        )
    return out
