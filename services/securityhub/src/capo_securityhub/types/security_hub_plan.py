"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityHubPlan``."""

from typing import Literal, TypeAlias, cast

"""<p>The Security Hub plan for an account in an Amazon Web Services Region. Valid values are the following:</p> <ul> <li> <p> <code>SECURITYHUB</code> - The standard Security Hub plan.</p> </li> <li> <p> <code>SECURITYHUB_ESSENTIALS</code> - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (<code>NETWORK_SCANNING</code>), that aren't available with the <code>SECURITYHUB</code> plan.</p> </li> </ul>"""
SecurityHubPlan: TypeAlias = Literal[
    "SECURITYHUB",
    "SECURITYHUB_ESSENTIALS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityHubPlan) -> str:
    return value


def _deserialize_json(data: str) -> SecurityHubPlan:
    return cast(SecurityHubPlan, data)
