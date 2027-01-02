"""Generated from Smithy shape ``com.amazonaws.vpclattice#RegisterTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_failure_list
    import capo_vpc_lattice.types.target_list


class RegisterTargetsResponse(TypedDict, closed=True):
    successful: NotRequired["capo_vpc_lattice.types.target_list.TargetList"]
    """<p>The targets that were successfully registered.</p>"""
    unsuccessful: NotRequired[
        "capo_vpc_lattice.types.target_failure_list.TargetFailureList"
    ]
    """<p>The targets that were not registered.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterTargetsResponse:
    out: RegisterTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("successful") is not None:
        import capo_vpc_lattice.types.target_list

        out["successful"] = capo_vpc_lattice.types.target_list._deserialize_json(
            data["successful"]
        )
    if data.get("unsuccessful") is not None:
        import capo_vpc_lattice.types.target_failure_list

        out["unsuccessful"] = (
            capo_vpc_lattice.types.target_failure_list._deserialize_json(
                data["unsuccessful"]
            )
        )
    return out
