"""Generated from Smithy shape ``com.amazonaws.context#SignInUrl``."""

from typing import TypeAlias

"""<p>An identity provider sign-in URL. It must use HTTPS, be a single line, and contain no whitespace, separator, control, or format characters (such as zero-width or bidirectional marks, which could disguise the link that end users see). It must include a host and can't include user information or a fragment. Its percent-encoded form can be at most 2,048 characters. AWS Context passes the URL to end users as the <code>login_hint</code> query parameter of <code>mcpServerUrl</code>.</p>"""
SignInUrl: TypeAlias = str
