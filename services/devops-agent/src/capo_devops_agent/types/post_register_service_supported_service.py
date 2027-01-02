"""Generated from Smithy shape ``com.amazonaws.devopsagent#PostRegisterServiceSupportedService``."""

from typing import Literal, TypeAlias

"""<p>Services that can be registered via the post-registration API (excludes OAuth 3LO services).</p>"""
PostRegisterServiceSupportedService: TypeAlias = Literal[
    "dynatrace",
    "servicenow",
    "pagerduty",
    "gitlab",
    "eventChannel",
    "mcpservernewrelic",
    "mcpservergrafana",
    "mcpserverdatadog",
    "mcpserver",
    "mcpserversplunk",
    "azureidentity",
    "mcpserversigv4",
    "remoteagent",
    "remoteagentsigv4",
    "agentspace",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PostRegisterServiceSupportedService) -> str:
    return value
