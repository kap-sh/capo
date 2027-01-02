"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingType``."""

from typing import Literal, TypeAlias, cast

"""<p>How users of the access control application are authenticated. Valid values are the following:</p> <ul> <li> <p> <code>EXTERNAL_IDP_PUBLIC_AUTH_CODE</code>: An external OpenID Connect IdP, using the authorization code flow with PKCE and a public client.</p> </li> <li> <p> <code>EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE</code>: An external OpenID Connect IdP, using the authorization code flow with a confidential client that has a client secret.</p> </li> <li> <p> <code>QUICK_MANAGED_AUTH_CODE</code>: Quick Sight authenticates users.</p> </li> <li> <p> <code>IDC_AUTH_CODE</code>: IAM Identity Center authenticates users.</p> </li> </ul>"""
IdpAuthorizingType: TypeAlias = Literal[
    "EXTERNAL_IDP_PUBLIC_AUTH_CODE",
    "EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE",
    "QUICK_MANAGED_AUTH_CODE",
    "IDC_AUTH_CODE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IdpAuthorizingType) -> str:
    return value


def _deserialize_json(data: str) -> IdpAuthorizingType:
    return cast(IdpAuthorizingType, data)
