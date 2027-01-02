"""Generated from Smithy shape ``com.amazonaws.shield#DescribeEmergencyContactSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_shield.types.emergency_contact_list


class DescribeEmergencyContactSettingsResponse(TypedDict, closed=True):
    emergency_contact_list: NotRequired[
        "capo_shield.types.emergency_contact_list.EmergencyContactList"
    ]
    """<p>A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEmergencyContactSettingsResponse:
    out: DescribeEmergencyContactSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmergencyContactList") is not None:
        import capo_shield.types.emergency_contact_list

        out["emergency_contact_list"] = (
            capo_shield.types.emergency_contact_list._deserialize_aws_json_1_1(
                data["EmergencyContactList"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEmergencyContactSettingsResponse:
    out: DescribeEmergencyContactSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmergencyContactList") is not None:
        import capo_shield.types.emergency_contact_list

        out["emergency_contact_list"] = (
            capo_shield.types.emergency_contact_list._deserialize_cbor(
                data["EmergencyContactList"]
            )
        )
    return out
