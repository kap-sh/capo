"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsIamAccessKeySessionContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_iam_access_key_session_context_attributes
    import capo_securityhub.types.aws_iam_access_key_session_context_session_issuer


class AwsIamAccessKeySessionContext(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_securityhub.types.aws_iam_access_key_session_context_attributes.AwsIamAccessKeySessionContextAttributes"
    ]
    """<p>Attributes of the session that the key was used for.</p>"""
    session_issuer: NotRequired[
        "capo_securityhub.types.aws_iam_access_key_session_context_session_issuer.AwsIamAccessKeySessionContextSessionIssuer"
    ]
    """<p>Information about the entity that created the session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsIamAccessKeySessionContext) -> dict:
    out: dict = {}
    if "attributes" in value:
        import capo_securityhub.types.aws_iam_access_key_session_context_attributes

        out["Attributes"] = (
            capo_securityhub.types.aws_iam_access_key_session_context_attributes._serialize_json(
                value["attributes"]
            )
        )
    if "session_issuer" in value:
        import capo_securityhub.types.aws_iam_access_key_session_context_session_issuer

        out["SessionIssuer"] = (
            capo_securityhub.types.aws_iam_access_key_session_context_session_issuer._serialize_json(
                value["session_issuer"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsIamAccessKeySessionContext:
    out: AwsIamAccessKeySessionContext = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_securityhub.types.aws_iam_access_key_session_context_attributes

        out["attributes"] = (
            capo_securityhub.types.aws_iam_access_key_session_context_attributes._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("SessionIssuer") is not None:
        import capo_securityhub.types.aws_iam_access_key_session_context_session_issuer

        out["session_issuer"] = (
            capo_securityhub.types.aws_iam_access_key_session_context_session_issuer._deserialize_json(
                data["SessionIssuer"]
            )
        )
    return out
