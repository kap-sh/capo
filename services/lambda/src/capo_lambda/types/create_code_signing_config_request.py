"""Generated from Smithy shape ``com.amazonaws.lambda#CreateCodeSigningConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.allowed_publishers
    import capo_lambda.types.code_signing_policies
    import capo_lambda.types.description
    import capo_lambda.types.tags


class CreateCodeSigningConfigRequest(TypedDict, closed=True):
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>Descriptive name for this code signing configuration.</p>"""
    allowed_publishers: "capo_lambda.types.allowed_publishers.AllowedPublishers"
    """<p>Signing profiles for this code signing configuration.</p>"""
    code_signing_policies: NotRequired[
        "capo_lambda.types.code_signing_policies.CodeSigningPolicies"
    ]
    """<p>The code signing policies define the actions to take if the validation checks fail. </p>"""
    tags: NotRequired["capo_lambda.types.tags.Tags"]
    """<p>A list of tags to add to the code signing configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCodeSigningConfigRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    import capo_lambda.types.allowed_publishers

    out["AllowedPublishers"] = capo_lambda.types.allowed_publishers._serialize_json(
        value["allowed_publishers"]
    )
    if "code_signing_policies" in value:
        import capo_lambda.types.code_signing_policies

        out["CodeSigningPolicies"] = (
            capo_lambda.types.code_signing_policies._serialize_json(
                value["code_signing_policies"]
            )
        )
    if "tags" in value:
        import capo_lambda.types.tags

        out["Tags"] = capo_lambda.types.tags._serialize_json(value["tags"])
    return out
