"""Generated from Smithy shape ``com.amazonaws.ssm#CreateAssociationResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.association_description


class CreateAssociationResult(TypedDict, closed=True):
    association_description: NotRequired[
        "capo_ssm.types.association_description.AssociationDescription"
    ]
    """<p>Information about the association.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAssociationResult:
    out: CreateAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("AssociationDescription") is not None:
        import capo_ssm.types.association_description

        out["association_description"] = (
            capo_ssm.types.association_description._deserialize_aws_json_1_1(
                data["AssociationDescription"]
            )
        )
    return out


def _redact_sensitive(value: CreateAssociationResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "association_description" in value:
        import capo_ssm.types.association_description

        out["association_description"] = (
            capo_ssm.types.association_description._redact_sensitive(
                value["association_description"]
            )
        )
    return out
