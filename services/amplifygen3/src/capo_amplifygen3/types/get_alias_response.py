"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.alias_arn
    import capo_amplifygen3.types.alias_name
    import capo_amplifygen3.types.alias_type
    import capo_amplifygen3.types.alias_url
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.gradual_rollout_state
    import capo_amplifygen3.types.routing_config


class GetAliasResponse(TypedDict, closed=True):
    alias_name: "capo_amplifygen3.types.alias_name.AliasName"
    """<p>The name of the alias.</p>"""
    alias_arn: "capo_amplifygen3.types.alias_arn.AliasArn"
    """<p>The Amazon Resource Name (ARN) of the alias.</p>"""
    type: "capo_amplifygen3.types.alias_type.AliasType"
    """<p>The type of the alias.</p>"""
    url: NotRequired["capo_amplifygen3.types.alias_url.AliasUrl"]
    """<p>The URL of the alias.</p>"""
    routing_config: NotRequired["capo_amplifygen3.types.routing_config.RoutingConfig"]
    """<p>The traffic routing configuration.</p>"""
    gradual_rollout_config: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
    ]
    """<p>The gradual rollout settings.</p>"""
    gradual_rollout_state: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_state.GradualRolloutState"
    ]
    """<p>The current state of the gradual rollout.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the alias was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the alias was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAliasResponse) -> dict:
    out: dict = {}
    out["AliasName"] = value["alias_name"]
    out["AliasArn"] = value["alias_arn"]
    import capo_amplifygen3.types.alias_type

    out["Type"] = capo_amplifygen3.types.alias_type.serialize_json(value["type"])
    if "url" in value:
        out["Url"] = value["url"]
    if "routing_config" in value:
        import capo_amplifygen3.types.routing_config

        out["RoutingConfig"] = capo_amplifygen3.types.routing_config.serialize_json(
            value["routing_config"]
        )
    if "gradual_rollout_config" in value:
        import capo_amplifygen3.types.gradual_rollout_config

        out["GradualRolloutConfig"] = (
            capo_amplifygen3.types.gradual_rollout_config.serialize_json(
                value["gradual_rollout_config"]
            )
        )
    if "gradual_rollout_state" in value:
        import capo_amplifygen3.types.gradual_rollout_state

        out["GradualRolloutState"] = (
            capo_amplifygen3.types.gradual_rollout_state.serialize_json(
                value["gradual_rollout_state"]
            )
        )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetAliasResponse:
    out: GetAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("AliasName") is not None:
        out["alias_name"] = data["AliasName"]
    else:
        out["alias_name"] = ""
    if data.get("AliasArn") is not None:
        out["alias_arn"] = data["AliasArn"]
    else:
        out["alias_arn"] = ""
    if data.get("Type") is not None:
        import capo_amplifygen3.types.alias_type

        out["type"] = capo_amplifygen3.types.alias_type.deserialize_json(data["Type"])
    else:
        import typing

        out["type"] = typing.cast("capo_amplifygen3.types.alias_type.AliasType", "")
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("RoutingConfig") is not None:
        import capo_amplifygen3.types.routing_config

        out["routing_config"] = capo_amplifygen3.types.routing_config.deserialize_json(
            data["RoutingConfig"]
        )
    if data.get("GradualRolloutConfig") is not None:
        import capo_amplifygen3.types.gradual_rollout_config

        out["gradual_rollout_config"] = (
            capo_amplifygen3.types.gradual_rollout_config.deserialize_json(
                data["GradualRolloutConfig"]
            )
        )
    if data.get("GradualRolloutState") is not None:
        import capo_amplifygen3.types.gradual_rollout_state

        out["gradual_rollout_state"] = (
            capo_amplifygen3.types.gradual_rollout_state.deserialize_json(
                data["GradualRolloutState"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
