"""Generated from Smithy shape ``com.amazonaws.acm#UsageTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.resource_arn
    import capo_acm.types.resource_identifier


class UsageTargetArnMember(TypedDict, closed=True):
    Arn: "capo_acm.types.resource_arn.ResourceArn"


class UsageTargetResourceIdentifierMember(TypedDict, closed=True):
    ResourceIdentifier: "capo_acm.types.resource_identifier.ResourceIdentifier"


UsageTarget: TypeAlias = (
    UsageTargetArnMember | UsageTargetResourceIdentifierMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UsageTarget:
    if data.get("Arn") is not None:
        return {"Arn": data["Arn"]}
    elif data.get("ResourceIdentifier") is not None:
        import capo_acm.types.resource_identifier

        return {
            "ResourceIdentifier": capo_acm.types.resource_identifier._deserialize_aws_json_1_1(
                data["ResourceIdentifier"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("UsageTarget: no recognized variant key")
