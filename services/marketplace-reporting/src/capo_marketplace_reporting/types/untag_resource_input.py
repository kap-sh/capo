"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to untag."""
    tag_keys: "capo_marketplace_reporting.types.tag_key_list.TagKeyList"
    """The tag keys to remove."""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_marketplace_reporting.types.tag_key_list

    out["tagKeys"] = capo_marketplace_reporting.types.tag_key_list.serialize_json(
        value["tag_keys"]
    )
    return out


def deserialize_json(data: dict) -> UntagResourceInput:
    out: UntagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_marketplace_reporting.types.tag_key_list

        out["tag_keys"] = (
            capo_marketplace_reporting.types.tag_key_list.deserialize_json(
                data["tagKeys"]
            )
        )
    else:
        out["tag_keys"] = []
    return out
