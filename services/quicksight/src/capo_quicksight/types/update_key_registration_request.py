"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateKeyRegistrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.key_registration


class UpdateKeyRegistrationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the customer managed key registration that you want to update.</p>"""
    key_registration: "capo_quicksight.types.key_registration.KeyRegistration"
    """<p>A list of <code>RegisteredCustomerManagedKey</code> objects to be updated to the Quick Sight account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateKeyRegistrationRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.key_registration

    out["KeyRegistration"] = capo_quicksight.types.key_registration._serialize_json(
        value["key_registration"]
    )
    return out
