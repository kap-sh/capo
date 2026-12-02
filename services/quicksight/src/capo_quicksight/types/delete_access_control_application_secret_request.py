"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteAccessControlApplicationSecretRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class DeleteAccessControlApplicationSecretRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the access control application.</p>"""
    client_secret_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the client secret.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAccessControlApplicationSecretRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAccessControlApplicationSecretRequest:
    out: DeleteAccessControlApplicationSecretRequest = {}  # type: ignore[typeddict-item]
    return out
