"""Generated from Smithy shape ``com.amazonaws.codaaccess#IssueGrantContextOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_coda_access.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda_access.types.grant_context


class IssueGrantContextOutput(TypedDict, closed=True):
    grant_context: "capo_coda_access.types.grant_context.GrantContext"
    """<p>The issued grant context.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IssueGrantContextOutput:
    out: IssueGrantContextOutput = {}  # type: ignore[typeddict-item]
    if data.get("GrantContext") is not None:
        import capo_coda_access.types.grant_context

        out["grant_context"] = (
            capo_coda_access.types.grant_context._deserialize_aws_json_1_0(
                data["GrantContext"]
            )
        )
    else:
        raise DeserializationError("IssueGrantContextOutput.grant_context required")
    return out


def _redact_sensitive(value: IssueGrantContextOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "grant_context" in value:
        import capo_coda_access.types.grant_context

        out["grant_context"] = capo_coda_access.types.grant_context._redact_sensitive(
            value["grant_context"]
        )
    return out
