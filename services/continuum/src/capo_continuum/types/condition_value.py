"""Generated from Smithy shape ``com.amazonaws.continuum#ConditionValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError, SerializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.condition_scalar
    import capo_continuum.types.condition_string_set
    import capo_continuum.types.inspector_severity
    import capo_continuum.types.package_identity


class ConditionValuePackageIdentityMember(TypedDict, closed=True):
    packageIdentity: "capo_continuum.types.package_identity.PackageIdentity"


class ConditionValueSeverityMember(TypedDict, closed=True):
    severity: "capo_continuum.types.inspector_severity.InspectorSeverity"


class ConditionValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_continuum.types.condition_scalar.ConditionScalar"


class ConditionValueStringSetMember(TypedDict, closed=True):
    stringSet: "capo_continuum.types.condition_string_set.ConditionStringSet"


ConditionValue: TypeAlias = (
    ConditionValuePackageIdentityMember
    | ConditionValueSeverityMember
    | ConditionValueStringValueMember
    | ConditionValueStringSetMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConditionValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "packageIdentity" in value:
        import capo_continuum.types.package_identity

        return {
            "packageIdentity": capo_continuum.types.package_identity._serialize_json(
                value["packageIdentity"]
            )
        }
    elif "severity" in value:
        import capo_continuum.types.inspector_severity

        return {
            "severity": capo_continuum.types.inspector_severity._serialize_json(
                value["severity"]
            )
        }
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "stringSet" in value:
        import capo_continuum.types.condition_string_set

        return {
            "stringSet": capo_continuum.types.condition_string_set._serialize_json(
                value["stringSet"]
            )
        }
    else:
        raise SerializationError("ConditionValue: no variant present")


def _deserialize_json(data: dict) -> ConditionValue:
    if data.get("packageIdentity") is not None:
        import capo_continuum.types.package_identity

        return {
            "packageIdentity": capo_continuum.types.package_identity._deserialize_json(
                data["packageIdentity"]
            )
        }
    elif data.get("severity") is not None:
        import capo_continuum.types.inspector_severity

        return {
            "severity": capo_continuum.types.inspector_severity._deserialize_json(
                data["severity"]
            )
        }
    elif data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("stringSet") is not None:
        import capo_continuum.types.condition_string_set

        return {
            "stringSet": capo_continuum.types.condition_string_set._deserialize_json(
                data["stringSet"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ConditionValue: no recognized variant key")
