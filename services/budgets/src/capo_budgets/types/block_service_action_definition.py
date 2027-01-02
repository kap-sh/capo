"""Generated from Smithy shape ``com.amazonaws.budgets#BlockServiceActionDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.blocked_service


class BlockServiceActionDefinition(TypedDict, closed=True):
    service: "capo_budgets.types.blocked_service.BlockedService"
    """<p>The service to block.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BlockServiceActionDefinition) -> dict:
    out: dict = {}
    import capo_budgets.types.blocked_service

    out["Service"] = capo_budgets.types.blocked_service._serialize_aws_json_1_1(
        value["service"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BlockServiceActionDefinition:
    out: BlockServiceActionDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_budgets.types.blocked_service

        out["service"] = capo_budgets.types.blocked_service._deserialize_aws_json_1_1(
            data["Service"]
        )
    else:
        import typing

        out["service"] = typing.cast(
            "capo_budgets.types.blocked_service.BlockedService", ""
        )
    return out
