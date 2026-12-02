"""Generated from Smithy shape ``com.amazonaws.cloudextensions#FieldConstraint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.constraint_value_sources


class FieldConstraint(TypedDict, closed=True):
    field: NotRequired["str"]
    """The path of the field that failed validation, with nested members joined by dots, such as `versionPolicy.versionSelector`."""
    value: NotRequired["str"]
    """The value the constraint evaluated: the field's value, or its length when the constraint is len."""
    constraint: NotRequired["str"]
    """The reason why the field's value is invalid."""
    constraint_values_from: NotRequired[
        "capo_cloudextensions.types.constraint_value_sources.ConstraintValueSources"
    ]
    """Where each of the constraint's values came from, when any was read from another field. Each entry is the path of that field, or a {label} such as {account.maxExtensionSize} for a value the caller doesn't set."""


# --- restJson1 ser/de ---
def serialize_json(value: FieldConstraint) -> dict:
    out: dict = {}
    if "field" in value:
        out["field"] = value["field"]
    if "value" in value:
        out["value"] = value["value"]
    if "constraint" in value:
        out["constraint"] = value["constraint"]
    if "constraint_values_from" in value:
        import capo_cloudextensions.types.constraint_value_sources

        out["constraintValuesFrom"] = (
            capo_cloudextensions.types.constraint_value_sources.serialize_json(
                value["constraint_values_from"]
            )
        )
    return out


def deserialize_json(data: dict) -> FieldConstraint:
    out: FieldConstraint = {}  # type: ignore[typeddict-item]
    if data.get("field") is not None:
        out["field"] = data["field"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("constraint") is not None:
        out["constraint"] = data["constraint"]
    if data.get("constraintValuesFrom") is not None:
        import capo_cloudextensions.types.constraint_value_sources

        out["constraint_values_from"] = (
            capo_cloudextensions.types.constraint_value_sources.deserialize_json(
                data["constraintValuesFrom"]
            )
        )
    return out
