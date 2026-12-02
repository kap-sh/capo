"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FieldConstraint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.constraint


class FieldConstraint(TypedDict, closed=True):
    field: "str"
    """The member's path from the input: a.b for a nested member, a[0] for a list element, a[key] for a map value."""
    value: NotRequired["str"]
    """The value as sent. It is omitted for a missing member, a length or union failure, and a @sensitive member."""
    constraint: "capo_appconfigcloudextension.types.constraint.Constraint"
    """The constraint the value failed."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FieldConstraint) -> dict:
    out: dict = {}
    out["field"] = value["field"]
    if "value" in value:
        out["value"] = value["value"]
    import capo_appconfigcloudextension.types.constraint

    out["constraint"] = (
        capo_appconfigcloudextension.types.constraint.serialize_aws_json_1_1(
            value["constraint"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> FieldConstraint:
    out: FieldConstraint = {}  # type: ignore[typeddict-item]
    if data.get("field") is not None:
        out["field"] = data["field"]
    else:
        out["field"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("constraint") is not None:
        import capo_appconfigcloudextension.types.constraint

        out["constraint"] = (
            capo_appconfigcloudextension.types.constraint.deserialize_aws_json_1_1(
                data["constraint"]
            )
        )
    else:
        out["constraint"] = {"$unknown": {"name": ""}}
    return out
