"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendAuthPasswordPolicyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__double
    import capo_amplifybackend.types.list_of_additional_constraints_element


class UpdateBackendAuthPasswordPolicyConfig(TypedDict, closed=True):
    additional_constraints: NotRequired[
        "capo_amplifybackend.types.list_of_additional_constraints_element.ListOfAdditionalConstraintsElement"
    ]
    """<p>Describes additional constraints on password requirements to sign in to the auth resource, configured as a part of your Amplify project.</p>"""
    minimum_length: NotRequired["capo_amplifybackend.types.__double.__double"]
    """<p>Describes the minimum length of the password required to sign in to the auth resource, configured as a part of your Amplify project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBackendAuthPasswordPolicyConfig) -> dict:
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
