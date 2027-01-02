"""Generated from Smithy shape ``com.amazonaws.acm#AcmeExternalAccountBindingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.acme_endpoint_arn
    import capo_acm.types.acme_external_account_binding_arn
    import capo_acm.types.role_arn


class AcmeExternalAccountBindingSummary(TypedDict, closed=True):
    acme_external_account_binding_arn: NotRequired[
        "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the ACME external account binding.</p>"""
    acme_endpoint_arn: NotRequired["capo_acm.types.acme_endpoint_arn.AcmeEndpointArn"]
    """<p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>"""
    role_arn: NotRequired["capo_acm.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role associated with the external account binding.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The time at which the external account binding expires.</p>"""
    revoked_at: NotRequired["datetime.datetime"]
    """<p>The time at which the external account binding was revoked.</p>"""
    last_used_at: NotRequired["datetime.datetime"]
    """<p>The time at which the external account binding was last used.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time at which the external account binding was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the external account binding was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcmeExternalAccountBindingSummary:
    out: AcmeExternalAccountBindingSummary = {}  # type: ignore[typeddict-item]
    if data.get("AcmeExternalAccountBindingArn") is not None:
        out["acme_external_account_binding_arn"] = data["AcmeExternalAccountBindingArn"]
    if data.get("AcmeEndpointArn") is not None:
        out["acme_endpoint_arn"] = data["AcmeEndpointArn"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("ExpiresAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["expires_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["ExpiresAt"]
        )
    if data.get("RevokedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["revoked_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["RevokedAt"]
        )
    if data.get("LastUsedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["last_used_at"] = (
            capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
                data["LastUsedAt"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["created_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
