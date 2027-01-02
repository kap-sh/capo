"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#StringAttributeConstraintsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type


class StringAttributeConstraintsType(TypedDict, closed=True):
    min_length: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The minimum length of a string attribute value.</p>"""
    max_length: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The maximum length of a string attribute value. Must be a number less than or equal to <code>2^1023</code>, represented as a string with a length of 131072 characters or fewer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StringAttributeConstraintsType) -> dict:
    out: dict = {}
    if "min_length" in value:
        out["MinLength"] = value["min_length"]
    if "max_length" in value:
        out["MaxLength"] = value["max_length"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> StringAttributeConstraintsType:
    out: StringAttributeConstraintsType = {}  # type: ignore[typeddict-item]
    if data.get("MinLength") is not None:
        out["min_length"] = data["MinLength"]
    if data.get("MaxLength") is not None:
        out["max_length"] = data["MaxLength"]
    return out
