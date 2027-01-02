"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CancelPointInTimeRecoveryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.restoration_type


class CancelPointInTimeRecoveryResponse(TypedDict, closed=True):
    restoration: NotRequired[
        "capo_cognito_identity_provider.types.restoration_type.RestorationType"
    ]
    """<p>The details of the canceled recovery, including its status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelPointInTimeRecoveryResponse:
    out: CancelPointInTimeRecoveryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Restoration") is not None:
        import capo_cognito_identity_provider.types.restoration_type

        out["restoration"] = (
            capo_cognito_identity_provider.types.restoration_type._deserialize_aws_json_1_1(
                data["Restoration"]
            )
        )
    return out
