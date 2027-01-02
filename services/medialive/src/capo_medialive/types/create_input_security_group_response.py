"""Generated from Smithy shape ``com.amazonaws.medialive#CreateInputSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.input_security_group


class CreateInputSecurityGroupResponse(TypedDict, closed=True):
    security_group: NotRequired[
        "capo_medialive.types.input_security_group.InputSecurityGroup"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateInputSecurityGroupResponse:
    out: CreateInputSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityGroup") is not None:
        import capo_medialive.types.input_security_group

        out["security_group"] = (
            capo_medialive.types.input_security_group._deserialize_json(
                data["securityGroup"]
            )
        )
    return out
