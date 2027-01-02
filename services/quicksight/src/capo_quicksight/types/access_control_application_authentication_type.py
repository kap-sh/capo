"""Generated from Smithy shape ``com.amazonaws.quicksight#AccessControlApplicationAuthenticationType``."""

from typing import Literal, TypeAlias, cast

"""<p>The authentication protocol that the access control application uses. Valid values are <code>OIDC</code>.</p>"""
AccessControlApplicationAuthenticationType: TypeAlias = Literal["OIDC",]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlApplicationAuthenticationType) -> str:
    return value


def _deserialize_json(data: str) -> AccessControlApplicationAuthenticationType:
    return cast(AccessControlApplicationAuthenticationType, data)
