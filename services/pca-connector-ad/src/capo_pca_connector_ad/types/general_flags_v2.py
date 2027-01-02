"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#GeneralFlagsV2``."""

from typing_extensions import NotRequired, TypedDict


class GeneralFlagsV2(TypedDict, closed=True):
    auto_enrollment: NotRequired["bool"]
    """<p>Allows certificate issuance using autoenrollment. Set to TRUE to allow autoenrollment.</p>"""
    machine_type: NotRequired["bool"]
    """<p>Defines if the template is for machines or users. Set to TRUE if the template is for machines. Set to FALSE if the template is for users.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeneralFlagsV2) -> dict:
    out: dict = {}
    if "auto_enrollment" in value:
        out["AutoEnrollment"] = value["auto_enrollment"]
    if "machine_type" in value:
        out["MachineType"] = value["machine_type"]
    return out


def _deserialize_json(data: dict) -> GeneralFlagsV2:
    out: GeneralFlagsV2 = {}  # type: ignore[typeddict-item]
    if data.get("AutoEnrollment") is not None:
        out["auto_enrollment"] = data["AutoEnrollment"]
    if data.get("MachineType") is not None:
        out["machine_type"] = data["MachineType"]
    return out
