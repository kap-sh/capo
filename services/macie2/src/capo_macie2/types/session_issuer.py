"""Generated from Smithy shape ``com.amazonaws.macie2#SessionIssuer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class SessionIssuer(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that owns the entity that was used to get the credentials.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the source account, Identity and Access Management (IAM) user, or role that was used to get the credentials.</p>"""
    principal_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the entity that was used to get the credentials.</p>"""
    type: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The source of the temporary security credentials, such as Root, IAMUser, or Role.</p>"""
    user_name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name or alias of the user or role that issued the session. This value is null if the credentials were obtained from a root account that doesn't have an alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionIssuer:
    out: SessionIssuer = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("userName") is not None:
        out["user_name"] = data["userName"]
    return out
