"""Generated from Smithy shape ``com.amazonaws.route53resolver#PutResolverRulePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.boolean


class PutResolverRulePolicyResponse(TypedDict, closed=True):
    return_value: "capo_route53resolver.types.boolean.Boolean"
    """<p>Whether the <code>PutResolverRulePolicy</code> request was successful.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutResolverRulePolicyResponse:
    out: PutResolverRulePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReturnValue") is not None:
        out["return_value"] = data["ReturnValue"]
    else:
        out["return_value"] = False
    return out
