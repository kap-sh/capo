"""Generated from Smithy shape ``com.amazonaws.acm#FindingScope``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.series_finding_context


class FindingScopeSeriesMember(TypedDict, closed=True):
    Series: "capo_acm.types.series_finding_context.SeriesFindingContext"


FindingScope: TypeAlias = FindingScopeSeriesMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FindingScope:
    if data.get("Series") is not None:
        import capo_acm.types.series_finding_context

        return {
            "Series": capo_acm.types.series_finding_context._deserialize_aws_json_1_1(
                data["Series"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FindingScope: no recognized variant key")
