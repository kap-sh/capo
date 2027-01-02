"""Generated from Smithy shape ``com.amazonaws.organizations#UpdateResponsibilityTransferResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.responsibility_transfer


class UpdateResponsibilityTransferResponse(TypedDict, closed=True):
    responsibility_transfer: NotRequired[
        "capo_organizations.types.responsibility_transfer.ResponsibilityTransfer"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateResponsibilityTransferResponse:
    out: UpdateResponsibilityTransferResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResponsibilityTransfer") is not None:
        import capo_organizations.types.responsibility_transfer

        out["responsibility_transfer"] = (
            capo_organizations.types.responsibility_transfer._deserialize_aws_json_1_1(
                data["ResponsibilityTransfer"]
            )
        )
    return out


def _redact_sensitive(value: UpdateResponsibilityTransferResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "responsibility_transfer" in value:
        import capo_organizations.types.responsibility_transfer

        out["responsibility_transfer"] = (
            capo_organizations.types.responsibility_transfer._redact_sensitive(
                value["responsibility_transfer"]
            )
        )
    return out
