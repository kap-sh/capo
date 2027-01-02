"""Generated from Smithy shape ``com.amazonaws.medialive#ListInputSecurityGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_input_security_group
    import capo_medialive.types.__string


class ListInputSecurityGroupsResponse(TypedDict, closed=True):
    input_security_groups: NotRequired[
        "capo_medialive.types.__list_of_input_security_group.__listOfInputSecurityGroup"
    ]
    """List of input security groups"""
    next_token: NotRequired["capo_medialive.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputSecurityGroupsResponse:
    out: ListInputSecurityGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("inputSecurityGroups") is not None:
        import capo_medialive.types.__list_of_input_security_group

        out["input_security_groups"] = (
            capo_medialive.types.__list_of_input_security_group._deserialize_json(
                data["inputSecurityGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
