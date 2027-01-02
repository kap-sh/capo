"""Generated from Smithy shape ``com.amazonaws.quicksight#AuthorizedTargetsByService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.authorized_targets_list
    import capo_quicksight.types.service_type


class AuthorizedTargetsByService(TypedDict, closed=True):
    service: NotRequired["capo_quicksight.types.service_type.ServiceType"]
    """<p>The name of the Amazon Web Services service.</p>"""
    authorized_targets: NotRequired[
        "capo_quicksight.types.authorized_targets_list.AuthorizedTargetsList"
    ]
    """<p>Aist of authorized targets that are represented by IAM Identity Center application ARNs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthorizedTargetsByService:
    out: AuthorizedTargetsByService = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_quicksight.types.service_type

        out["service"] = capo_quicksight.types.service_type._deserialize_json(
            data["Service"]
        )
    if data.get("AuthorizedTargets") is not None:
        import capo_quicksight.types.authorized_targets_list

        out["authorized_targets"] = (
            capo_quicksight.types.authorized_targets_list._deserialize_json(
                data["AuthorizedTargets"]
            )
        )
    return out
