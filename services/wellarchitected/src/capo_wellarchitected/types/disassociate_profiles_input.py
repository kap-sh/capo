"""Generated from Smithy shape ``com.amazonaws.wellarchitected#DisassociateProfilesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_arns
    import capo_wellarchitected.types.workload_id


class DisassociateProfilesInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    profile_arns: NotRequired["capo_wellarchitected.types.profile_arns.ProfileArns"]
    """<p>The list of profile ARNs to disassociate from the workload.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateProfilesInput) -> dict:
    out: dict = {}
    if "profile_arns" in value:
        import capo_wellarchitected.types.profile_arns

        out["ProfileArns"] = capo_wellarchitected.types.profile_arns.serialize_json(
            value["profile_arns"]
        )
    return out


def deserialize_json(data: dict) -> DisassociateProfilesInput:
    out: DisassociateProfilesInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    else:
        out["workload_id"] = ""
    if data.get("ProfileArns") is not None:
        import capo_wellarchitected.types.profile_arns

        out["profile_arns"] = capo_wellarchitected.types.profile_arns.deserialize_json(
            data["ProfileArns"]
        )
    return out
