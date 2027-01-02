"""Generated from Smithy shape ``com.amazonaws.mgn#OperationUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mgn.errors import SerializationError
from capo_mgn.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mgn.types.create_operation
    import capo_mgn.types.delete_operation
    import capo_mgn.types.merge_operation
    import capo_mgn.types.split_operation
    import capo_mgn.types.update_operation
    import capo_mgn.types.update_operation_v2


class OperationUnionMergeMember(TypedDict, closed=True):
    merge: "capo_mgn.types.merge_operation.MergeOperation"


class OperationUnionSplitMember(TypedDict, closed=True):
    split: "capo_mgn.types.split_operation.SplitOperation"


class OperationUnionDeleteMember(TypedDict, closed=True):
    delete: "capo_mgn.types.delete_operation.DeleteOperation"


class OperationUnionUpdateMember(TypedDict, closed=True):
    update: "capo_mgn.types.update_operation.UpdateOperation"


class OperationUnionUpdateV2Member(TypedDict, closed=True):
    updateV2: "capo_mgn.types.update_operation_v2.UpdateOperationV2"


class OperationUnionCreateMember(TypedDict, closed=True):
    create: "capo_mgn.types.create_operation.CreateOperation"


OperationUnion: TypeAlias = (
    OperationUnionMergeMember
    | OperationUnionSplitMember
    | OperationUnionDeleteMember
    | OperationUnionUpdateMember
    | OperationUnionUpdateV2Member
    | OperationUnionCreateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OperationUnion) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OperationUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "merge" in value:
        import capo_mgn.types.merge_operation

        return {"merge": capo_mgn.types.merge_operation._serialize_json(value["merge"])}
    elif "split" in value:
        import capo_mgn.types.split_operation

        return {"split": capo_mgn.types.split_operation._serialize_json(value["split"])}
    elif "delete" in value:
        import capo_mgn.types.delete_operation

        return {
            "delete": capo_mgn.types.delete_operation._serialize_json(value["delete"])
        }
    elif "update" in value:
        import capo_mgn.types.update_operation

        return {
            "update": capo_mgn.types.update_operation._serialize_json(value["update"])
        }
    elif "updateV2" in value:
        import capo_mgn.types.update_operation_v2

        return {
            "updateV2": capo_mgn.types.update_operation_v2._serialize_json(
                value["updateV2"]
            )
        }
    elif "create" in value:
        import capo_mgn.types.create_operation

        return {
            "create": capo_mgn.types.create_operation._serialize_json(value["create"])
        }
    else:
        raise SerializationError("OperationUnion: no variant present")
