"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DeleteIdentityProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.subresource_arn


class DeleteIdentityProviderRequest(TypedDict, closed=True):
    identity_provider_arn: "capo_workspaces_web.types.subresource_arn.SubresourceARN"
    """<p>The ARN of the identity provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIdentityProviderRequest) -> dict:
    out: dict = {}
    return out
