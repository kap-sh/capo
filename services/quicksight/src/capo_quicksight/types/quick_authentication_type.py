"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationType``."""

from typing import Literal, TypeAlias, cast

"""<p>How the external client authenticates to Quick Sight. The only valid value is <code>QUICK_MANAGED_PUBLIC_AUTH_CODE</code>: A public client that uses PKCE. Quick Sight generates the client ID.</p>"""
QuickAuthenticationType: TypeAlias = Literal["QUICK_MANAGED_PUBLIC_AUTH_CODE",]


# --- restJson1 ser/de ---
def _serialize_json(value: QuickAuthenticationType) -> str:
    return value


def _deserialize_json(data: str) -> QuickAuthenticationType:
    return cast(QuickAuthenticationType, data)
