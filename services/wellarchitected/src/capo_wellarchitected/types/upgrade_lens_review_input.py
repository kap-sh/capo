"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpgradeLensReviewInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.milestone_name
    import capo_wellarchitected.types.workload_id


class UpgradeLensReviewInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    milestone_name: NotRequired[
        "capo_wellarchitected.types.milestone_name.MilestoneName"
    ]
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: UpgradeLensReviewInput) -> dict:
    out: dict = {}
    if "milestone_name" in value:
        out["MilestoneName"] = value["milestone_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    return out


def deserialize_json(data: dict) -> UpgradeLensReviewInput:
    out: UpgradeLensReviewInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    else:
        out["workload_id"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("MilestoneName") is not None:
        out["milestone_name"] = data["MilestoneName"]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    return out
