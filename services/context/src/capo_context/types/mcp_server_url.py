"""Generated from Smithy shape ``com.amazonaws.context#McpServerUrl``."""

from typing import TypeAlias

"""<p>The MCP server URL that AWS Context builds for an agent context that uses workforce sign-in. Output only. The URL is the agent context's MCP endpoint with two query parameters: <code>login_hint</code>, which is the percent-encoded <code>signInUrl</code>, and <code>tenantId</code>, an opaque ID that AWS Context assigns to that sign-in URL in your account. Don't parse <code>tenantId</code>.</p>"""
McpServerUrl: TypeAlias = str
