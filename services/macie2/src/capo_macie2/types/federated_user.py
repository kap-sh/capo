"""Generated from Smithy shape ``com.amazonaws.macie2#FederatedUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.session_context


class FederatedUser(TypedDict, closed=True):
    access_key_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services access key ID that identifies the credentials.</p>"""
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that owns the entity that was used to get the credentials.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the entity that was used to get the credentials.</p>"""
    principal_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the entity that was used to get the credentials.</p>"""
    session_context: NotRequired["capo_macie2.types.session_context.SessionContext"]
    """<p>The details of the session that was created for the credentials, including the entity that issued the session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FederatedUser:
    out: FederatedUser = {}  # type: ignore[typeddict-item]
    if data.get("accessKeyId") is not None:
        out["access_key_id"] = data["accessKeyId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    if data.get("sessionContext") is not None:
        import capo_macie2.types.session_context

        out["session_context"] = capo_macie2.types.session_context._deserialize_json(
            data["sessionContext"]
        )
    return out
