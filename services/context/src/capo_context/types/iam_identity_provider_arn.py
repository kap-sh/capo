"""Generated from Smithy shape ``com.amazonaws.context#IamIdentityProviderArn``."""

from typing import TypeAlias

"""<p>An IAM OIDC (<code>oidc-provider/&lt;host&gt;[:&lt;port&gt;][/&lt;path&gt;]</code>) or SAML (<code>saml-provider/&lt;name&gt;</code>) identity provider ARN. The host is ASCII letters, digits, <code>.</code>, <code>_</code> and <code>-</code>, starting with a letter or digit. The path is printable ASCII without <code>?</code> or <code>#</code>. The SAML name is 1 to 128 ASCII letters, digits and <code>_+=,.@-</code>.</p>"""
IamIdentityProviderArn: TypeAlias = str
