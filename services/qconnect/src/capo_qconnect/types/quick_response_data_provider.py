"""Generated from Smithy shape ``com.amazonaws.qconnect#QuickResponseDataProvider``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.quick_response_content


class QuickResponseDataProviderContentMember(TypedDict, closed=True):
    content: "capo_qconnect.types.quick_response_content.QuickResponseContent"


QuickResponseDataProvider: TypeAlias = (
    QuickResponseDataProviderContentMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: QuickResponseDataProvider) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QuickResponseDataProvider: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "content" in value:
        return {"content": value["content"]}
    else:
        raise SerializationError("QuickResponseDataProvider: no variant present")


def _redact_sensitive(value: QuickResponseDataProvider) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
