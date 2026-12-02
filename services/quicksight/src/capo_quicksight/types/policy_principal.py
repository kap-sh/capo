"""Generated from Smithy shape ``com.amazonaws.quicksight#PolicyPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.principal_arn
    import capo_quicksight.types.principal_type
    import capo_quicksight.types.revision


class PolicyPrincipal(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the user, group, or account.</p>"""
    principal_type: NotRequired["capo_quicksight.types.principal_type.PrincipalType"]
    """<p>The type of the principal.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the assignment was last updated.</p>"""
    revision: NotRequired["capo_quicksight.types.revision.Revision"]
    """<p>The current revision of the assignment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyPrincipal) -> dict:
    out: dict = {}
    out["PrincipalArn"] = value["principal_arn"]
    if "principal_type" in value:
        import capo_quicksight.types.principal_type

        out["PrincipalType"] = capo_quicksight.types.principal_type.serialize_json(
            value["principal_type"]
        )
    if "updated_at" in value:
        import capo_quicksight.types._prelude.timestamp

        out["UpdatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    if "revision" in value:
        out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> PolicyPrincipal:
    out: PolicyPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    if data.get("PrincipalType") is not None:
        import capo_quicksight.types.principal_type

        out["principal_type"] = capo_quicksight.types.principal_type.deserialize_json(
            data["PrincipalType"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["updated_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
