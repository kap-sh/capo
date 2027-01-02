"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#IdentityCenterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.idc_instance_arn


class IdentityCenterConfiguration(TypedDict, closed=True):
    idc_instance_arn: (
        "capo_credentialbroker_control.types.idc_instance_arn.IdcInstanceArn"
    )
    """<p>Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityCenterConfiguration) -> dict:
    out: dict = {}
    out["idcInstanceArn"] = value["idc_instance_arn"]
    return out


def _deserialize_json(data: dict) -> IdentityCenterConfiguration:
    out: IdentityCenterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("idcInstanceArn") is not None:
        out["idc_instance_arn"] = data["idcInstanceArn"]
    else:
        out["idc_instance_arn"] = ""
    return out
