"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedPrincipal``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.subscribed_group
    import capo_datazone.types.subscribed_iam_principal
    import capo_datazone.types.subscribed_project
    import capo_datazone.types.subscribed_user


class SubscribedPrincipalProjectMember(TypedDict, closed=True):
    project: "capo_datazone.types.subscribed_project.SubscribedProject"


class SubscribedPrincipalUserMember(TypedDict, closed=True):
    user: "capo_datazone.types.subscribed_user.SubscribedUser"


class SubscribedPrincipalGroupMember(TypedDict, closed=True):
    group: "capo_datazone.types.subscribed_group.SubscribedGroup"


class SubscribedPrincipalIamMember(TypedDict, closed=True):
    iam: "capo_datazone.types.subscribed_iam_principal.SubscribedIamPrincipal"


SubscribedPrincipal: TypeAlias = (
    SubscribedPrincipalProjectMember
    | SubscribedPrincipalUserMember
    | SubscribedPrincipalGroupMember
    | SubscribedPrincipalIamMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubscribedPrincipal:
    if data.get("project") is not None:
        import capo_datazone.types.subscribed_project

        return {
            "project": capo_datazone.types.subscribed_project._deserialize_json(
                data["project"]
            )
        }
    elif data.get("user") is not None:
        import capo_datazone.types.subscribed_user

        return {
            "user": capo_datazone.types.subscribed_user._deserialize_json(data["user"])
        }
    elif data.get("group") is not None:
        import capo_datazone.types.subscribed_group

        return {
            "group": capo_datazone.types.subscribed_group._deserialize_json(
                data["group"]
            )
        }
    elif data.get("iam") is not None:
        import capo_datazone.types.subscribed_iam_principal

        return {
            "iam": capo_datazone.types.subscribed_iam_principal._deserialize_json(
                data["iam"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SubscribedPrincipal: no recognized variant key")


def _redact_sensitive(value: SubscribedPrincipal) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "project" in value:
        import capo_datazone.types.subscribed_project

        out["project"] = capo_datazone.types.subscribed_project._redact_sensitive(
            value["project"]
        )
    if "user" in value:
        import capo_datazone.types.subscribed_user

        out["user"] = capo_datazone.types.subscribed_user._redact_sensitive(
            value["user"]
        )
    if "group" in value:
        import capo_datazone.types.subscribed_group

        out["group"] = capo_datazone.types.subscribed_group._redact_sensitive(
            value["group"]
        )
    return out
