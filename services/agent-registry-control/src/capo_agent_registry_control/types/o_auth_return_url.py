"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#OAuthReturnUrl``."""

from typing import TypeAlias

"""<p>A URL of up to 2,048 characters that uses the <code>https</code> scheme, in lowercase, and a public domain name rather than an IP address. The URL can include a query string, but not a user name, password, or fragment. Only <code>localhost</code>, <code>127.0.0.1</code>, and <code>[::1]</code> can also use <code>http</code>.</p>"""
OAuthReturnUrl: TypeAlias = str
