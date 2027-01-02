"""Generated from Smithy shape ``com.amazonaws.appstream#BatchDisassociateUserStackRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.user_stack_association_list


class BatchDisassociateUserStackRequest(TypedDict, closed=True):
    user_stack_associations: NotRequired[
        "capo_appstream.types.user_stack_association_list.UserStackAssociationList"
    ]
    """<p>The list of UserStackAssociation objects.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDisassociateUserStackRequest) -> dict:
    out: dict = {}
    if "user_stack_associations" in value:
        import capo_appstream.types.user_stack_association_list

        out["UserStackAssociations"] = (
            capo_appstream.types.user_stack_association_list._serialize_aws_json_1_1(
                value["user_stack_associations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchDisassociateUserStackRequest) -> dict:
    out: dict = {}
    if "user_stack_associations" in value:
        import capo_appstream.types.user_stack_association_list

        out["UserStackAssociations"] = (
            capo_appstream.types.user_stack_association_list._serialize_cbor(
                value["user_stack_associations"]
            )
        )
    return out


def _redact_sensitive(value: BatchDisassociateUserStackRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_stack_associations" in value:
        import capo_appstream.types.user_stack_association_list

        out["user_stack_associations"] = (
            capo_appstream.types.user_stack_association_list._redact_sensitive(
                value["user_stack_associations"]
            )
        )
    return out
