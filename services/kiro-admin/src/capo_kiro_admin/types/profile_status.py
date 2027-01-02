"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ProfileStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a profile. - `ACTIVE` - The profile is ready to use. - `CREATING` - The profile is being created. - `CREATE_FAILED` - The profile couldn't be created. - `UPDATING` - The profile is being updated. - `UPDATE_FAILED` - The profile couldn't be updated. - `DELETING` - The profile is being deleted. - `DELETE_FAILED` - The profile couldn't be deleted."""
ProfileStatus: TypeAlias = Literal[
    "ACTIVE",
    "CREATING",
    "CREATE_FAILED",
    "UPDATING",
    "UPDATE_FAILED",
    "DELETING",
    "DELETE_FAILED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ProfileStatus:
    return cast(ProfileStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ProfileStatus:
    return cast(ProfileStatus, data)
