"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#OnBehalfOfDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.on_behalf_of_principal_string


class OnBehalfOfDetails(TypedDict, closed=True):
    subject: NotRequired[
        "capo_mwaa_serverless.types.on_behalf_of_principal_string.OnBehalfOfPrincipalString"
    ]
    """<p>The display identifier from the identity context that the workflow or workflow run carries, such as an email address or user ID.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OnBehalfOfDetails) -> dict:
    out: dict = {}
    if "subject" in value:
        out["Subject"] = value["subject"]
    return out


def deserialize_aws_json_1_0(data: dict) -> OnBehalfOfDetails:
    out: OnBehalfOfDetails = {}  # type: ignore[typeddict-item]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    return out


def redact_sensitive(value: OnBehalfOfDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subject" in value:
        out["subject"] = "*** Sensitive Data Redacted ***"
    return out
