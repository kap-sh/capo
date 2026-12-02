"""Generated from Smithy shape ``com.amazonaws.cloudextensions#StringSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.format_type
    import capo_cloudextensions.types.non_negative_integer
    import capo_cloudextensions.types.string_1_256
    import capo_cloudextensions.types.string_enum_list


class StringSetting(TypedDict, closed=True):
    default: NotRequired["capo_cloudextensions.types.string_1_256.String_1_256"]
    """The default value used when the deployer does not provide one."""
    format: NotRequired["capo_cloudextensions.types.format_type.FormatType"]
    """A named format constraint that implies additional validation (e.g. 'arn' or 'filepath')."""
    pattern: NotRequired["capo_cloudextensions.types.string_1_256.String_1_256"]
    """A regular expression the value must match."""
    enum: NotRequired["capo_cloudextensions.types.string_enum_list.StringEnumList"]
    """An explicit list of allowed values. The deployer must choose from this set."""
    min_length: NotRequired[
        "capo_cloudextensions.types.non_negative_integer.NonNegativeInteger"
    ]
    """The shortest length the value may have."""
    max_length: NotRequired[
        "capo_cloudextensions.types.non_negative_integer.NonNegativeInteger"
    ]
    """The longest length the value may have. Must be greater than 0 and at least minLength."""


# --- restJson1 ser/de ---
def serialize_json(value: StringSetting) -> dict:
    out: dict = {}
    if "default" in value:
        out["default"] = value["default"]
    if "format" in value:
        import capo_cloudextensions.types.format_type

        out["format"] = capo_cloudextensions.types.format_type.serialize_json(
            value["format"]
        )
    if "pattern" in value:
        out["pattern"] = value["pattern"]
    if "enum" in value:
        import capo_cloudextensions.types.string_enum_list

        out["enum"] = capo_cloudextensions.types.string_enum_list.serialize_json(
            value["enum"]
        )
    if "min_length" in value:
        out["minLength"] = value["min_length"]
    if "max_length" in value:
        out["maxLength"] = value["max_length"]
    return out


def deserialize_json(data: dict) -> StringSetting:
    out: StringSetting = {}  # type: ignore[typeddict-item]
    if data.get("default") is not None:
        out["default"] = data["default"]
    if data.get("format") is not None:
        import capo_cloudextensions.types.format_type

        out["format"] = capo_cloudextensions.types.format_type.deserialize_json(
            data["format"]
        )
    if data.get("pattern") is not None:
        out["pattern"] = data["pattern"]
    if data.get("enum") is not None:
        import capo_cloudextensions.types.string_enum_list

        out["enum"] = capo_cloudextensions.types.string_enum_list.deserialize_json(
            data["enum"]
        )
    if data.get("minLength") is not None:
        out["min_length"] = data["minLength"]
    if data.get("maxLength") is not None:
        out["max_length"] = data["maxLength"]
    return out
