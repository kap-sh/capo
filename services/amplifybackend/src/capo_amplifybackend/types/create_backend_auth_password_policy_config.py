"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendAuthPasswordPolicyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__double
    import capo_amplifybackend.types.list_of_additional_constraints_element


class CreateBackendAuthPasswordPolicyConfig(TypedDict, closed=True):
    additional_constraints: NotRequired[
        "capo_amplifybackend.types.list_of_additional_constraints_element.ListOfAdditionalConstraintsElement"
    ]
    """<p>Additional constraints for the password used to access the backend of your Amplify project.</p>"""
    minimum_length: NotRequired["capo_amplifybackend.types.__double.__double"]
    """<p>The minimum length of the password used to access the backend of your Amplify project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackendAuthPasswordPolicyConfig) -> dict:
    out: dict = {}
    if "additional_constraints" in value:
        import capo_amplifybackend.types.list_of_additional_constraints_element

        out["additionalConstraints"] = (
            capo_amplifybackend.types.list_of_additional_constraints_element._serialize_json(
                value["additional_constraints"]
            )
        )
    if "minimum_length" in value:
        out["minimumLength"] = (
            "NaN"
            if value["minimum_length"] != value["minimum_length"]
            else "Infinity"
            if value["minimum_length"] == float("inf")
            else "-Infinity"
            if value["minimum_length"] == float("-inf")
            else value["minimum_length"]
        )
    return out


def _deserialize_json(data: dict) -> CreateBackendAuthPasswordPolicyConfig:
    out: CreateBackendAuthPasswordPolicyConfig = {}  # type: ignore[typeddict-item]
    if data.get("additionalConstraints") is not None:
        import capo_amplifybackend.types.list_of_additional_constraints_element

        out["additional_constraints"] = (
            capo_amplifybackend.types.list_of_additional_constraints_element._deserialize_json(
                data["additionalConstraints"]
            )
        )
    if data.get("minimumLength") is not None:
        out["minimum_length"] = float(data["minimumLength"])
    return out
