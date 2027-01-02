"""Generated from Smithy shape ``com.amazonaws.inspector2#ResourceState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_inspector2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_inspector2.types.state

ResourceState = TypedDict(
    "ResourceState",
    {
        "ec2": "capo_inspector2.types.state.State",
        "ecr": "capo_inspector2.types.state.State",
        "lambda": NotRequired["capo_inspector2.types.state.State"],
        "lambda_code": NotRequired["capo_inspector2.types.state.State"],
        "code_repository": NotRequired["capo_inspector2.types.state.State"],
        "ami": NotRequired["capo_inspector2.types.state.State"],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceState:
    out: ResourceState = {}  # type: ignore[typeddict-item]
    if data.get("ec2") is not None:
        import capo_inspector2.types.state

        out["ec2"] = capo_inspector2.types.state._deserialize_json(data["ec2"])
    else:
        raise DeserializationError("ResourceState.ec2 required")
    if data.get("ecr") is not None:
        import capo_inspector2.types.state

        out["ecr"] = capo_inspector2.types.state._deserialize_json(data["ecr"])
    else:
        raise DeserializationError("ResourceState.ecr required")
    if data.get("lambda") is not None:
        import capo_inspector2.types.state

        out["lambda"] = capo_inspector2.types.state._deserialize_json(data["lambda"])
    if data.get("lambdaCode") is not None:
        import capo_inspector2.types.state

        out["lambda_code"] = capo_inspector2.types.state._deserialize_json(
            data["lambdaCode"]
        )
    if data.get("codeRepository") is not None:
        import capo_inspector2.types.state

        out["code_repository"] = capo_inspector2.types.state._deserialize_json(
            data["codeRepository"]
        )
    if data.get("ami") is not None:
        import capo_inspector2.types.state

        out["ami"] = capo_inspector2.types.state._deserialize_json(data["ami"])
    return out
