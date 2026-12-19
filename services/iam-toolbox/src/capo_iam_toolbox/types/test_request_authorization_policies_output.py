"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#TestRequestAuthorizationPoliciesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam_toolbox.types.authorization_context
    import capo_iam_toolbox.types.evaluations


class TestRequestAuthorizationPoliciesOutput(TypedDict, closed=True):
    request_context: "capo_iam_toolbox.types.authorization_context.AuthorizationContext"
    """<p>The request context for the captured authorization request.</p>"""
    evaluations: "capo_iam_toolbox.types.evaluations.Evaluations"
    """<p>The evaluations produced with the replacement documents and the captured versions of policies that you don't replace. Each evaluation shows how a single action and resource pair was evaluated, including the context, effect, checks, and any policies that matched.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestRequestAuthorizationPoliciesOutput) -> dict:
    out: dict = {}
    import capo_iam_toolbox.types.authorization_context

    out["requestContext"] = capo_iam_toolbox.types.authorization_context.serialize_json(
        value["request_context"]
    )
    import capo_iam_toolbox.types.evaluations

    out["evaluations"] = capo_iam_toolbox.types.evaluations.serialize_json(
        value["evaluations"]
    )
    return out


def deserialize_json(data: dict) -> TestRequestAuthorizationPoliciesOutput:
    out: TestRequestAuthorizationPoliciesOutput = {}  # type: ignore[typeddict-item]
    if data.get("requestContext") is not None:
        import capo_iam_toolbox.types.authorization_context

        out["request_context"] = (
            capo_iam_toolbox.types.authorization_context.deserialize_json(
                data["requestContext"]
            )
        )
    else:
        out["request_context"] = {}
    if data.get("evaluations") is not None:
        import capo_iam_toolbox.types.evaluations

        out["evaluations"] = capo_iam_toolbox.types.evaluations.deserialize_json(
            data["evaluations"]
        )
    else:
        out["evaluations"] = []
    return out
