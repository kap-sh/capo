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
def _serialize_json(value: DisassociateProfilesInput) -> dict:
    out: dict = {}
    if "profile_arns" in value:
        import capo_wellarchitected.types.profile_arns

        out["ProfileArns"] = capo_wellarchitected.types.profile_arns._serialize_json(
            value["profile_arns"]
        )
    return out
