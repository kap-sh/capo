"""Generated from Smithy shape ``com.amazonaws.codaaccess#ProvidedContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda_access.types.context_assertion
    import capo_coda_access.types.context_provider_arn


class ProvidedContext(TypedDict, closed=True):
    provider_arn: "capo_coda_access.types.context_provider_arn.ContextProviderArn"
    """<p>The ARN of the IAM CODA context provider for STS.</p>"""
    context_assertion: "capo_coda_access.types.context_assertion.ContextAssertion"
    """<p>The signed, opaque assertion. Pass it through unaltered; any change invalidates it.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ProvidedContext) -> dict:
    out: dict = {}
    out["ProviderArn"] = value["provider_arn"]
    out["ContextAssertion"] = value["context_assertion"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ProvidedContext:
    out: ProvidedContext = {}  # type: ignore[typeddict-item]
    if data.get("ProviderArn") is not None:
        out["provider_arn"] = data["ProviderArn"]
    else:
        out["provider_arn"] = ""
    if data.get("ContextAssertion") is not None:
        out["context_assertion"] = data["ContextAssertion"]
    else:
        out["context_assertion"] = ""
    return out


def redact_sensitive(value: ProvidedContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "context_assertion" in value:
        out["context_assertion"] = "*** Sensitive Data Redacted ***"
    return out
