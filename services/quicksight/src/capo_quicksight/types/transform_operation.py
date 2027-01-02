"""Generated from Smithy shape ``com.amazonaws.quicksight#TransformOperation``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.cast_column_type_operation
    import capo_quicksight.types.create_columns_operation
    import capo_quicksight.types.filter_operation
    import capo_quicksight.types.override_dataset_parameter_operation
    import capo_quicksight.types.project_operation
    import capo_quicksight.types.rename_column_operation
    import capo_quicksight.types.tag_column_operation
    import capo_quicksight.types.untag_column_operation


class TransformOperationProjectOperationMember(TypedDict, closed=True):
    ProjectOperation: "capo_quicksight.types.project_operation.ProjectOperation"


class TransformOperationFilterOperationMember(TypedDict, closed=True):
    FilterOperation: "capo_quicksight.types.filter_operation.FilterOperation"


class TransformOperationCreateColumnsOperationMember(TypedDict, closed=True):
    CreateColumnsOperation: (
        "capo_quicksight.types.create_columns_operation.CreateColumnsOperation"
    )


class TransformOperationRenameColumnOperationMember(TypedDict, closed=True):
    RenameColumnOperation: (
        "capo_quicksight.types.rename_column_operation.RenameColumnOperation"
    )


class TransformOperationCastColumnTypeOperationMember(TypedDict, closed=True):
    CastColumnTypeOperation: (
        "capo_quicksight.types.cast_column_type_operation.CastColumnTypeOperation"
    )


class TransformOperationTagColumnOperationMember(TypedDict, closed=True):
    TagColumnOperation: "capo_quicksight.types.tag_column_operation.TagColumnOperation"


class TransformOperationUntagColumnOperationMember(TypedDict, closed=True):
    UntagColumnOperation: (
        "capo_quicksight.types.untag_column_operation.UntagColumnOperation"
    )


class TransformOperationOverrideDatasetParameterOperationMember(TypedDict, closed=True):
    OverrideDatasetParameterOperation: "capo_quicksight.types.override_dataset_parameter_operation.OverrideDatasetParameterOperation"


TransformOperation: TypeAlias = (
    TransformOperationProjectOperationMember
    | TransformOperationFilterOperationMember
    | TransformOperationCreateColumnsOperationMember
    | TransformOperationRenameColumnOperationMember
    | TransformOperationCastColumnTypeOperationMember
    | TransformOperationTagColumnOperationMember
    | TransformOperationUntagColumnOperationMember
    | TransformOperationOverrideDatasetParameterOperationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TransformOperation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TransformOperation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ProjectOperation" in value:
        import capo_quicksight.types.project_operation

        return {
            "ProjectOperation": capo_quicksight.types.project_operation._serialize_json(
                value["ProjectOperation"]
            )
        }
    elif "FilterOperation" in value:
        import capo_quicksight.types.filter_operation

        return {
            "FilterOperation": capo_quicksight.types.filter_operation._serialize_json(
                value["FilterOperation"]
            )
        }
    elif "CreateColumnsOperation" in value:
        import capo_quicksight.types.create_columns_operation

        return {
            "CreateColumnsOperation": capo_quicksight.types.create_columns_operation._serialize_json(
                value["CreateColumnsOperation"]
            )
        }
    elif "RenameColumnOperation" in value:
        import capo_quicksight.types.rename_column_operation

        return {
            "RenameColumnOperation": capo_quicksight.types.rename_column_operation._serialize_json(
                value["RenameColumnOperation"]
            )
        }
    elif "CastColumnTypeOperation" in value:
        import capo_quicksight.types.cast_column_type_operation

        return {
            "CastColumnTypeOperation": capo_quicksight.types.cast_column_type_operation._serialize_json(
                value["CastColumnTypeOperation"]
            )
        }
    elif "TagColumnOperation" in value:
        import capo_quicksight.types.tag_column_operation

        return {
            "TagColumnOperation": capo_quicksight.types.tag_column_operation._serialize_json(
                value["TagColumnOperation"]
            )
        }
    elif "UntagColumnOperation" in value:
        import capo_quicksight.types.untag_column_operation

        return {
            "UntagColumnOperation": capo_quicksight.types.untag_column_operation._serialize_json(
                value["UntagColumnOperation"]
            )
        }
    elif "OverrideDatasetParameterOperation" in value:
        import capo_quicksight.types.override_dataset_parameter_operation

        return {
            "OverrideDatasetParameterOperation": capo_quicksight.types.override_dataset_parameter_operation._serialize_json(
                value["OverrideDatasetParameterOperation"]
            )
        }
    else:
        raise SerializationError("TransformOperation: no variant present")


def _deserialize_json(data: dict) -> TransformOperation:
    if data.get("ProjectOperation") is not None:
        import capo_quicksight.types.project_operation

        return {
            "ProjectOperation": capo_quicksight.types.project_operation._deserialize_json(
                data["ProjectOperation"]
            )
        }
    elif data.get("FilterOperation") is not None:
        import capo_quicksight.types.filter_operation

        return {
            "FilterOperation": capo_quicksight.types.filter_operation._deserialize_json(
                data["FilterOperation"]
            )
        }
    elif data.get("CreateColumnsOperation") is not None:
        import capo_quicksight.types.create_columns_operation

        return {
            "CreateColumnsOperation": capo_quicksight.types.create_columns_operation._deserialize_json(
                data["CreateColumnsOperation"]
            )
        }
    elif data.get("RenameColumnOperation") is not None:
        import capo_quicksight.types.rename_column_operation

        return {
            "RenameColumnOperation": capo_quicksight.types.rename_column_operation._deserialize_json(
                data["RenameColumnOperation"]
            )
        }
    elif data.get("CastColumnTypeOperation") is not None:
        import capo_quicksight.types.cast_column_type_operation

        return {
            "CastColumnTypeOperation": capo_quicksight.types.cast_column_type_operation._deserialize_json(
                data["CastColumnTypeOperation"]
            )
        }
    elif data.get("TagColumnOperation") is not None:
        import capo_quicksight.types.tag_column_operation

        return {
            "TagColumnOperation": capo_quicksight.types.tag_column_operation._deserialize_json(
                data["TagColumnOperation"]
            )
        }
    elif data.get("UntagColumnOperation") is not None:
        import capo_quicksight.types.untag_column_operation

        return {
            "UntagColumnOperation": capo_quicksight.types.untag_column_operation._deserialize_json(
                data["UntagColumnOperation"]
            )
        }
    elif data.get("OverrideDatasetParameterOperation") is not None:
        import capo_quicksight.types.override_dataset_parameter_operation

        return {
            "OverrideDatasetParameterOperation": capo_quicksight.types.override_dataset_parameter_operation._deserialize_json(
                data["OverrideDatasetParameterOperation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TransformOperation: no recognized variant key")


def _redact_sensitive(value: TransformOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "FilterOperation" in value:
        import capo_quicksight.types.filter_operation

        out["FilterOperation"] = (
            capo_quicksight.types.filter_operation._redact_sensitive(
                value["FilterOperation"]
            )
        )
    if "CreateColumnsOperation" in value:
        import capo_quicksight.types.create_columns_operation

        out["CreateColumnsOperation"] = (
            capo_quicksight.types.create_columns_operation._redact_sensitive(
                value["CreateColumnsOperation"]
            )
        )
    if "TagColumnOperation" in value:
        import capo_quicksight.types.tag_column_operation

        out["TagColumnOperation"] = (
            capo_quicksight.types.tag_column_operation._redact_sensitive(
                value["TagColumnOperation"]
            )
        )
    return out
