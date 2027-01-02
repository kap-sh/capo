"""Generated from Smithy shape ``com.amazonaws.sagemaker#OidcMemberDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.groups


class OidcMemberDefinition(TypedDict, closed=True):
    groups: NotRequired["capo_sagemaker.types.groups.Groups"]
    """<p>A list of comma seperated strings that identifies user groups in your OIDC IdP. Each user group is made up of a group of private workers.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OidcMemberDefinition) -> dict:
    out: dict = {}
    if "groups" in value:
        import capo_sagemaker.types.groups

        out["Groups"] = capo_sagemaker.types.groups._serialize_aws_json_1_1(
            value["groups"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OidcMemberDefinition:
    out: OidcMemberDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_sagemaker.types.groups

        out["groups"] = capo_sagemaker.types.groups._deserialize_aws_json_1_1(
            data["Groups"]
        )
    return out
