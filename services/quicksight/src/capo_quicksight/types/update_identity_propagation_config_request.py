"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateIdentityPropagationConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.authorized_targets_list
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.service_type


class UpdateIdentityPropagationConfigRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the identity propagation configuration that you want to update.</p>"""
    service: "capo_quicksight.types.service_type.ServiceType"
    """<p>The name of the Amazon Web Services service that contains the authorized targets that you want to add or update.</p>"""
    authorized_targets: NotRequired[
        "capo_quicksight.types.authorized_targets_list.AuthorizedTargetsList"
    ]
    """<p>Specifies a list of application ARNs that represent the authorized targets for a service.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateIdentityPropagationConfigRequest) -> dict:
    out: dict = {}
    if "authorized_targets" in value:
        import capo_quicksight.types.authorized_targets_list

        out["AuthorizedTargets"] = (
            capo_quicksight.types.authorized_targets_list.serialize_json(
                value["authorized_targets"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateIdentityPropagationConfigRequest:
    out: UpdateIdentityPropagationConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("Service") is not None:
        import capo_quicksight.types.service_type

        out["service"] = capo_quicksight.types.service_type.deserialize_json(
            data["Service"]
        )
    else:
        import typing

        out["service"] = typing.cast(
            "capo_quicksight.types.service_type.ServiceType", ""
        )
    if data.get("AuthorizedTargets") is not None:
        import capo_quicksight.types.authorized_targets_list

        out["authorized_targets"] = (
            capo_quicksight.types.authorized_targets_list.deserialize_json(
                data["AuthorizedTargets"]
            )
        )
    return out
