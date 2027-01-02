"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#RdsDbSnapshotAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError, SerializationError
from capo_accessanalyzer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_accessanalyzer.types.rds_db_snapshot_account_ids_list


class RdsDbSnapshotAttributeValueAccountIdsMember(TypedDict, closed=True):
    accountIds: "capo_accessanalyzer.types.rds_db_snapshot_account_ids_list.RdsDbSnapshotAccountIdsList"


RdsDbSnapshotAttributeValue: TypeAlias = (
    RdsDbSnapshotAttributeValueAccountIdsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RdsDbSnapshotAttributeValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RdsDbSnapshotAttributeValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "accountIds" in value:
        import capo_accessanalyzer.types.rds_db_snapshot_account_ids_list

        return {
            "accountIds": capo_accessanalyzer.types.rds_db_snapshot_account_ids_list._serialize_json(
                value["accountIds"]
            )
        }
    else:
        raise SerializationError("RdsDbSnapshotAttributeValue: no variant present")


def _deserialize_json(data: dict) -> RdsDbSnapshotAttributeValue:
    if data.get("accountIds") is not None:
        import capo_accessanalyzer.types.rds_db_snapshot_account_ids_list

        return {
            "accountIds": capo_accessanalyzer.types.rds_db_snapshot_account_ids_list._deserialize_json(
                data["accountIds"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RdsDbSnapshotAttributeValue: no recognized variant key"
        )
